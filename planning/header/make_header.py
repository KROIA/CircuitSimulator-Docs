"""Draws the top-bar background: two circuits running like the app's simulation, side by side.

1. The contactor self-hold of banner.csim (next to this script), extended by a timing relay: a staggered start.
     L1 -> S1 (stop, push button NC) -> S2 (start, push button NO) -> Q1 coil and K1 timer coil (on-delay 3 s) -> N
           with the Q1 hold contact 13/14 parallel to S2
     L1 -> Q1 contact 23/24 -> M1 (motor 1~) and P1 (lamp) in parallel -> N
     L1 -> K1 delayed contact 17/18 -> M2 (motor 1~) -> N: M2 follows M1 after the delay.
   The self-hold part keeps the positions, wires and texts of banner.csim; K1 and M2 exist only here.
2. A logic circuit, a level-crossing wig-wag: S3 (logic switch) enables, G1 (clock 1 s) ticks,
     P2 = S3 AND G1 (K2), P3 = S3 XOR P2 (K3) = S3 AND NOT G1: the two red indicators blink in turn.

docs/assets/javascripts/header-circuit.js puts the drawing into the top bar, computes the signals (see there),
lets the visitor hold S1 and S2 and flip S3 with the mouse, and otherwise plays a demo.

Symbol shapes and text places from the app's library (core/resources/library/electrical-basics.csim and
logic-basics.csim), label sizes from core/src/render/SymbolPainter.h and SheetRenderer.cpp, colours from Theme.cpp
(dark), flow from Overlays.cpp. One unit = one grid step (20 px in the app).

The drawing is one picture; what changes with the simulation hangs on signals. The script sets the class "s-<signal>"
on the <svg> while a signal is 1, and generated CSS does the rest:
  x-<sig> shown only while 1, o-<sig> only while 0;  wires, dots and leads take a colour class by their net:
  n-<sig> an AC net (dead / L1, pulsing), g-<sig> a logic net (low / high); fills switch by classes from toggle().
Writes docs/assets/images/shared/header-circuit.svg with the hit areas #stop, #start and #enable.
Run: python planning/header/make_header.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "docs/assets/images/shared"

# Theme.cpp, makeDark()
INK, LABEL, DEAD, FILL = "#d7dae0", "#9aa1ad", "#4a505b", "#22262d"
L1, N, ON, LAMP, FLOW, WARN = "#c8814a", "#4dabf7", "#51cf66", "#ffd43b", "#ffe066", "#fab005"
HIGH, LOW = "#69db7c", "#1098ad"        # logicHigh, logicLow
RED = "#e03131"                          # indicator colour "Red" (logic-basics.csim)

LINE = 0.1                    # kLineWidth: 2 px
JUNCTION = 0.2                # kJunctionRadius: 4 px
FLOW_R, FLOW_GAP = 0.13, 0.8  # kFlowRadius 2.6 px, kFlowGap
FLOW_SWING = 4 / (2 * math.pi * 0.5)   # kFlowSpeedAc / omega at kDisplayFrequency 0.5 Hz
MOTOR_TURN = 360 / 380                  # s per turn: rate rule factor 380 deg/s
SPLINE = "0.37 0 0.63 1"                # a sine-like ease
TAG, LABEL_SIZE, TERMINAL, XREF = 1.0, 0.6, 0.72, 0.45   # kTagSize, kLabelSize, kTerminalSize, kCrossReferenceTextSize
DELAY_GAP, DELAY_LENGTH, DELAY_RADIUS = 0.2, 0.4, 0.25   # kDelayMarkGap, kDelayMarkLength, kDelayMarkRadius
PRESET = 3                              # K1 delay, s
CLOCK = 1                               # G1 period, s


def mix(under, over, alpha):          # SymbolPainter tokenColour(): tint over the paper
    a = [int(under[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(over[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * alpha):02x}" for x, y in zip(a, b))


def tints(colour):                    # kTintAlpha, kTintLitAlpha
    return mix(FILL, colour, 0.35), mix(FILL, colour, 0.9)


# banner.csim sheet coordinates. Parts stand upright, pins at centre y -2 / +2.
VIEW = (14.5, 21.5, 101, 10.5)           # x, y, width, height of the strip shown
Y, TOP, BOTTOM = 27, 20, 35             # part centres; the feeds, beyond the edges
X_S1, X_S2, X_HOLD, X_COIL, X_K1 = 19, 25, 29, 35, 41
X_Q1, X_M1, X_P1, X_K1C, X_M2 = 49, 55, 59, 65, 71
LX = 80                                 # logic: S3 and G1 centres; the rest follows

SIGNALS = ["stop", "start", "a", "q1", "s2f", "k1", "en", "clk", "h1", "h2"]   # see header-circuit.js
rules = {}                            # generated CSS, filled while drawing


def toggle(sig, prop, off, on):
    """A class whose `prop` is `off`, or `on` while `sig` is 1."""
    name = f"t{len(rules)}"
    rules[name] = f".{name}{{{prop}:{off}}}.s-{sig} .{name}{{{prop}:{on}}}"
    return name


def paint(net, attr):
    """attr="colour" for a stroke or fill: a fixed colour, "e:<sig>" (AC net) or "g:<sig>" (logic net)."""
    if net.startswith("#"):
        return f'{attr}="{net}"' + (' class="l"' if net == L1 else "")   # every stroke at L1 pulses
    kind, sig = net.split(":")
    return f'{attr}="currentColor" class="{"n" if kind == "e" else "g"}-{sig}"'


def poly(*points):
    return "M" + "L".join(f"{x:g} {y:g}" for x, y in points)


def wire(points, net, extra=""):
    return f'<path d="{poly(*points)}" {paint(net, "stroke")}{extra}/>'


def line(x1, y1, x2, y2, net, extra=""):
    return wire([(x1, y1), (x2, y2)], net, extra)


def dot(x, y, net):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{JUNCTION}" {paint(net, "fill")} stroke="none"/>'


def either(sig, off, on):             # one drawing while sig is 0, the other while 1
    return f'<g class="o-{sig}">{off}</g><g class="x-{sig}">{on}</g>'


def placed(x, body, y=Y):
    return f'<g transform="translate({x:g} {y:g})">{body}</g>'


def text(x, y, t, anchor="start", size=LABEL_SIZE, colour=LABEL, weight=600, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{colour}" stroke="none" '
            f'text-anchor="{anchor}" dominant-baseline="{"auto" if extra == "bottom" else "central"}">{t}</text>')


def tag(x, name, y=0, anchor="end"):   # the device tag, left of the part
    return text(x, y, "-" + name, anchor, TAG)


def terminals(top, bottom, right):   # 0.5 along the lead from the pin, 0.3 beside it
    side, anchor = (0.3, "start") if right else (-0.3, "end")
    return (text(side, -1.5, top, anchor, TERMINAL, weight=400)
            + text(side, 1.5, bottom, anchor, TERMINAL, weight=400))


def leads(net_in, net_out, half):
    return line(0, -2, 0, -half, net_in) + line(0, 2, 0, half, net_out)


def actuator(stretch, length):  # push button: dashed stem (scaled when pressed) and its bracket
    return (line(-1.2, 0, -1.2 + length * stretch, 0, INK, ' stroke-dasharray="0.15 0.15"')
            + f'<path d="M-0.95 -0.35H-1.2V0.35H-0.95" stroke="{INK}"/>')


def delay_mark(pivot, tip):     # SymbolPainter delayMarkShapes(), on-delay: strokes from the blade to a left half arc
    (px, py), (tx, ty) = pivot, tip
    blade_x = lambda y: px + (tx - px) * (y - py) / (ty - py)
    middle, half = (py + ty) / 2, DELAY_GAP / 2
    end = blade_x(middle) - DELAY_LENGTH
    reach = math.sqrt(DELAY_RADIUS ** 2 - half ** 2)
    strokes = "".join(line(blade_x(y), y, end - reach, y, INK) for y in (middle - half, middle + half))
    arc = (f'<path d="M{end:.3f} {middle + DELAY_RADIUS:.3f}A{DELAY_RADIUS} {DELAY_RADIUS} 0 0 1 {end:.3f} '
           f'{middle - DELAY_RADIUS:.3f}" stroke="{INK}"/>')
    return strokes + arc


def make_contact(sig, net_in, net_out, name, pins, button=False, xref="/1.3", delayed=False):
    """NO contact closed while sig is 1: the blade turns 28.6 deg (a timer's contact carries the delay mark)."""
    mark = delay_mark((0, 0.6), (-0.6, -0.5)) if delayed else ""
    blade = lambda angle: (f'<g transform="rotate({angle} 0 0.6)">{line(0, 0.6, -0.6, -0.5, net_out)}{mark}</g>')
    body = leads(net_in, net_out, 0.6) + either(sig, blade(0), blade(28.6)) + terminals(*pins, right=True)
    if button:
        return body + either(sig, actuator(1, 0.9), actuator(1.25, 0.9)) + tag(-1.7, name)
    return body + tag(-1.2, name) + text(-1.2, 1.07, xref, "end", XREF, weight=400)   # where the coil is


def break_button(sig, net_in, net_out, name):                       # NC push button, opened while sig is 1
    blade = lambda angle: f'<g transform="rotate({angle} 0 0.6)">{line(0, 0.6, 0.5, -0.73, net_out)}</g>'
    return (leads(net_in, net_out, 0.6) + line(0, -0.6, 0.6, -0.6, net_in) + either(sig, blade(0), blade(28.6))
            + either(sig, actuator(1, 1.4), actuator(1.35, 1.4)) + tag(-1.7, name) + terminals("1", "2", right=True))


def coil(sig, net_in):
    return (leads(net_in, N, 0.5)
            + f'<rect x="-0.8" y="-0.5" width="1.6" height="1" class="{toggle(sig, "fill", FILL, ON)}" stroke="{INK}"/>'
            + tag(-1.4, "Q1") + text(1.4, 1, "230V") + terminals("A1", "A2", right=False))


def timer_coil(sig, net_in, name):
    """On-delay timer coil: on while energised, a warn bar grows over it for the delay (class bar, CSS)."""
    return (leads(net_in, N, 0.5)
            + f'<rect x="-0.8" y="-0.5" width="1.6" height="1" class="{toggle(sig, "fill", FILL, ON)}" stroke="none"/>'
            + f'<rect x="-0.8" y="-0.5" width="1.6" height="1" fill="{WARN}" stroke="none" class="bar"/>'
            + f'<rect x="-0.8" y="-0.5" width="1.6" height="1" stroke="{INK}"/>'
            + f'<path d="M-0.8 -0.5H-0.4V0.5H-0.8M-0.8 -0.5L-0.4 0.5M-0.8 0.5L-0.4 -0.5" stroke="{INK}"/>'
            + tag(1.4, name, anchor="start") + text(1.4, 1, f"{PRESET} s") + text(1.4, 1.75, "230 V")
            + terminals("A1", "A2", right=False))


def glow_def(name, colour):   # kGlowReach 2.4 radii
    return (f'<radialGradient id="{name}"><stop offset="0" stop-color="{colour}" stop-opacity="0.75"/>'
            f'<stop offset="0.4167" stop-color="{colour}" stop-opacity="0.75"/>'
            f'<stop offset="0.6208" stop-color="{colour}" stop-opacity="0.3"/>'
            f'<stop offset="1" stop-color="{colour}" stop-opacity="0"/></radialGradient>')


def bulb(sig, colour, glow):  # the lamp's circle with its cross, lit and glowing while sig is 1
    tint, lit = tints(colour)
    return (f'<circle r="1.56" fill="url(#{glow})" stroke="none" class="x-{sig}"/>'
            + f'<circle r="0.65" class="{toggle(sig, "fill", tint, lit)}" stroke="{INK}"/>'
            + line(-0.45, -0.45, 0.45, 0.45, INK) + line(0.45, -0.45, -0.45, 0.45, INK))


def lamp(sig, net_in):
    return leads(net_in, N, 0.65) + bulb(sig, LAMP, "glow") + tag(-1.3, "P1") + terminals("X1", "X2", right=False)


def motor(sig, net_in, name):
    a = math.radians(68.75)           # the arc (start 0, sweep 68.75) is drawn only while on, and turns
    spin = (f'<animateTransform attributeName="transform" type="rotate" from="0" to="-360" '
            f'dur="{MOTOR_TURN:.3f}s" repeatCount="indefinite"/>')
    return (leads(net_in, N, 1) + f'<circle r="1" class="{toggle(sig, "fill", FILL, ON)}" stroke="{INK}"/>'
            + text(0, -0.2, "M", "middle", 0.75, INK, 700) + text(0, 0.45, "1~", "middle", 0.5, INK, 400)
            + tag(-1.5, name) + terminals("U1", "U2", right=False)
            + f'<g class="x-{sig}"><g><path d="M1.3 0A1.3 1.3 0 0 0 {1.3 * math.cos(a):.3f} {-1.3 * math.sin(a):.3f}" '
              f'stroke="{INK}"/>{spin}</g></g>')


# Logic parts (logic-basics.csim): a box 4 x 4 with its pins 1 outside, the tag above.
def logic_tag(name, above):
    return text(0, -above, "-" + name, "middle", TAG, extra="bottom")


def gate(sign, name, in1, in2, out):
    return (f'<rect x="-2" y="-2" width="4" height="4" fill="{FILL}" stroke="{INK}"/>'
            + text(0, -1.2, sign, "middle", 0.8, INK, 400)
            + line(-3, -1, -2, -1, in1) + line(-3, 1, -2, 1, in2) + line(2, 0, 3, 0, out) + logic_tag(name, 2.4))


def clock(name, out):
    return (f'<rect x="-2" y="-2" width="4" height="4" fill="{FILL}" stroke="{INK}"/>'
            + wire([(-1.2, 0.5), (-0.6, 0.5), (-0.6, -0.5), (0, -0.5), (0, 0.5), (0.6, 0.5), (0.6, -0.5), (1.2, -0.5)], INK)
            + line(2, 0, 3, 0, out) + logic_tag(name, 2.4)
            + f'<text x="0" y="2.4" font-size="{LABEL_SIZE}" font-weight="600" fill="{LABEL}" stroke="none" '
              f'text-anchor="middle" dominant-baseline="hanging">T {CLOCK} s</text>')


def logic_switch(sig, name, out):     # the blade turns 26.6 deg about (-0.8, 0.4), the box fills while on
    blade = lambda angle: f'<g transform="rotate({angle} -0.8 0.4)">{line(-0.8, 0.4, 0.6, -0.3, INK)}</g>'
    return (f'<rect x="-2" y="-1" width="4" height="2" class="{toggle(sig, "fill", FILL, ON)}" stroke="{INK}"/>'
            + line(-1.5, 0.4, -0.8, 0.4, INK) + line(0.8, 0.4, 1.5, 0.4, INK) + either(sig, blade(0), blade(26.6))
            + line(-0.1, 0.05, -0.1, -0.6, INK, ' stroke-dasharray="0.15 0.15"') + line(-0.4, -0.6, 0.2, -0.6, INK)
            + line(2, 0, 3, 0, out) + logic_tag(name, 1.4))


def indicator(sig, name, net_in):     # pin 2 left of the bulb, the tag right of it
    return line(-2, 0, -0.65, 0, net_in) + bulb(sig, RED, "glow-red") + tag(1, name, anchor="start")


def flow_path(sig, pieces):
    """AC flow dots on the pieces that carry current while sig is 1, drawn from L1 to N; they swing back and forth.
    Every path runs the same SMIL clock, so all dots swing together."""
    move = (f'<animate attributeName="stroke-dashoffset" values="{-FLOW_SWING:.3f};{FLOW_SWING:.3f};{-FLOW_SWING:.3f}" '
            f'keyTimes="0;0.5;1" calcMode="spline" keySplines="{SPLINE};{SPLINE}" dur="2s" repeatCount="indefinite"/>')
    return (f'<path class="x-{sig}" d="{"".join(poly(*p) for p in pieces)}" stroke="{FLOW}" stroke-width="{2 * FLOW_R}" '
            f'stroke-linecap="round" stroke-dasharray="0 {FLOW_GAP}">{move}</path>')


def flows():
    ctrl = [[(X_S1, TOP), (X_S1, Y - 0.6)], [(X_S1, Y + 0.6), (X_S1, 29), (21, 29), (21, 24), (27, 24), (27, 25)],
            [(27, 25), (X_HOLD, 25), (X_HOLD, Y - 0.6)], [(X_HOLD, Y + 0.6), (X_HOLD, 29), (27, 29)],
            [(27, 29), (27, 30), (31, 30), (31, 24), (X_COIL, 24), (X_COIL, Y - 0.5)], [(X_COIL, Y + 0.5), (X_COIL, BOTTOM)],
            [(X_COIL, 24), (X_K1, 24), (X_K1, Y - 0.5)], [(X_K1, Y + 0.5), (X_K1, 29), (X_COIL, 29)]]
    start = [[(27, 25), (X_S2, 25), (X_S2, Y - 0.6)], [(X_S2, Y + 0.6), (X_S2, 29), (27, 29)]]
    load = [[(X_Q1, TOP), (X_Q1, Y - 0.6)], [(X_Q1, Y + 0.6), (X_Q1, 29), (51, 29), (51, 24), (57, 24), (57, 25)],
            [(57, 25), (X_M1, 25), (X_M1, Y - 1)], [(X_M1, Y + 1), (X_M1, 29), (57, 29)],
            [(57, 25), (X_P1, 25), (X_P1, Y - 0.65)], [(X_P1, Y + 0.65), (X_P1, 29), (57, 29)], [(57, 29), (57, BOTTOM)]]
    late = [[(X_K1C, TOP), (X_K1C, Y - 0.6)], [(X_K1C, Y + 0.6), (X_K1C, 29), (67, 29), (67, 24), (X_M2, 24), (X_M2, Y - 1)],
            [(X_M2, Y + 1), (X_M2, BOTTOM)]]
    return flow_path("q1", ctrl + load) + flow_path("s2f", start) + flow_path("k1", late)


def power():
    a, b, c = "e:a", "e:q1", "e:k1"   # after S1; after S2 / the hold contact, and Q1 23/24; after K1 17/18
    return "".join([
        line(X_S1, TOP, X_S1, 25, L1), line(X_Q1, TOP, X_Q1, 25, L1), line(X_K1C, TOP, X_K1C, 25, L1),
        line(X_COIL, 29, X_COIL, BOTTOM, N), line(X_K1, 29, X_COIL, 29, N), dot(X_COIL, 29, N),
        wire([(X_M1, 29), (X_P1, 29)], N), line(57, 29, 57, BOTTOM, N), dot(57, 29, N), line(X_M2, 29, X_M2, BOTTOM, N),
        wire([(X_S1, 29), (21, 29), (21, 24), (27, 24), (27, 25)], a), wire([(X_S2, 25), (X_HOLD, 25)], a), dot(27, 25, a),
        wire([(X_S2, 29), (X_HOLD, 29)], b), wire([(27, 29), (27, 30), (31, 30), (31, 24), (X_COIL, 24), (X_COIL, 25)], b),
        dot(27, 29, b), wire([(X_COIL, 24), (X_K1, 24), (X_K1, 25)], b), dot(X_COIL, 24, b),
        wire([(X_Q1, 29), (51, 29), (51, 24), (57, 24), (57, 25)], b), wire([(X_M1, 25), (X_P1, 25)], b), dot(57, 25, b),
        wire([(X_K1C, 29), (67, 29), (67, 24), (X_M2, 24), (X_M2, 25)], c),
        placed(X_S1, break_button("stop", L1, a, "S1")),
        placed(X_S2, make_contact("start", a, b, "S2", ("1", "2"), button=True)),
        placed(X_HOLD, make_contact("q1", a, b, "Q1", ("13", "14"))),
        placed(X_COIL, coil("q1", b)), placed(X_K1, timer_coil("q1", b, "K1")),
        placed(X_Q1, make_contact("q1", L1, b, "Q1", ("23", "24"))),
        placed(X_M1, motor("q1", b, "M1")), placed(X_P1, lamp("q1", b)),
        placed(X_K1C, make_contact("k1", L1, c, "K1", ("17", "18"), xref="/1.4", delayed=True)),
        placed(X_M2, motor("k1", c, "M2")),
        flows()])


def logic():
    en, clk, h1, h2 = "g:en", "g:clk", "g:h1", "g:h2"
    x = LX
    and_x, xor_x = x + 9, x + 20
    return "".join([
        wire([(x + 3, 24), (x + 4, 24), (x + 4, 26), (and_x - 3, 26)], en),
        wire([(x + 4, 24), (x + 4, 22.8), (xor_x - 5, 22.8), (xor_x - 5, 26), (xor_x - 3, 26)], en), dot(x + 4, 24, en),
        wire([(x + 3, 29), (x + 5, 29), (x + 5, 28), (and_x - 3, 28)], clk),
        wire([(and_x + 3, 27), (and_x + 5, 27), (and_x + 5, 28), (xor_x - 3, 28)], h1), dot(and_x + 5, 28, h1),
        wire([(and_x + 5, 28), (and_x + 5, 30.6), (and_x + 6, 30.6)], h1),
        wire([(xor_x + 3, 27), (xor_x + 4, 27)], h2),
        placed(x, logic_switch("en", "S3", en), 24), placed(x, clock("G1", clk), 29),
        placed(and_x, gate("&amp;", "K2", en, clk, h1)), placed(xor_x, gate("=1", "K3", en, h1, h2)),
        placed(and_x + 8, indicator("h1", "P2", h1), 30.6), placed(xor_x + 6, indicator("h2", "P3", h2))])


def svg():
    body = power() + "\n" + logic()   # draws first, so `rules` is filled
    style = ['.l,.s-a .n-a,.s-q1 .n-q1,.s-k1 .n-k1{animation:pulse 2s ease-in-out infinite}',
             # In the app every wire at an AC phase pulses: phaseBrightness(), 0.3..1.0 at 0.5 Hz.
             '@keyframes pulse{0%,50%,100%{opacity:.65}25%{opacity:1}75%{opacity:.3}}',
             '@media (prefers-reduced-motion:reduce){.l,.s-a .n-a,.s-q1 .n-q1,.s-k1 .n-k1{animation:none}}',
             f'.bar{{transform-box:fill-box;transform-origin:left;transform:scaleX(0)}}'
             f'.s-q1 .bar{{transform:none;transition:transform {PRESET}s linear}}',
             '.hit{fill:transparent;cursor:pointer;pointer-events:all}']
    for s in SIGNALS:
        style.append(f'.x-{s}{{display:none}}.s-{s} .x-{s}{{display:inline}}.s-{s} .o-{s}{{display:none}}'
                     f'.n-{s}{{color:{DEAD}}}.s-{s} .n-{s}{{color:{L1}}}.g-{s}{{color:{LOW}}}.s-{s} .g-{s}{{color:{HIGH}}}')
    style += rules.values()
    hits = "".join(f'<rect id="{i}" class="hit" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"><title>{t}</title></rect>'
                   for i, x, y, w, h, t in (("stop", X_S1 - 3.6, Y - 1.3, 4.4, 2.6, "Hold to press S1 (stop)"),
                                            ("start", X_S2 - 3.6, Y - 1.3, 4.4, 2.6, "Hold to press S2 (start)"),
                                            ("enable", LX - 2.3, 22.7, 4.6, 2.6, "Click to switch S3 (enable)")))
    x, y, w, h = VIEW
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 12:g}" height="{h * 12:g}" viewBox="{x} {y} {w} {h}" '
            f'fill="none" stroke-width="{LINE}" stroke-linecap="round" stroke-linejoin="round" '
            f'font-family="Noto Sans, Roboto, Arial, sans-serif" data-preset="{PRESET}" data-clock="{CLOCK}">\n'
            f'<!-- Generated by planning/header/make_header.py; edit the script, not this file. -->\n'
            f'<style>{"".join(style)}</style>\n'
            f'<defs>{glow_def("glow", LAMP)}{glow_def("glow-red", RED)}</defs>\n'
            f'{body}\n{hits}\n</svg>\n')


if __name__ == "__main__":
    (OUT / "header-circuit.svg").write_text(svg(), encoding="utf-8")
    print("written:", OUT / "header-circuit.svg")
