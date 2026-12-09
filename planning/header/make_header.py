"""Draws the top-bar background: the contactor self-hold circuit of banner.csim (repo root), running like the
app's simulation. Positions, wires and texts are those of banner.csim / banner.png; the drawing shows the strip
between the feeds (L1 comes in at the top, N leaves at the bottom, both off the edge).

  L1 -> S1 (stop, push button NC) -> S2 (start, push button NO) -> Q1 coil (230 V) -> N
        with the Q1 hold contact 13/14 parallel to S2
  L1 -> Q1 contact 23/24 -> M1 (motor 1~) and P1 (lamp) in parallel -> N

docs/assets/javascripts/header-circuit.js puts the drawing into the top bar, runs the logic
Q1 = not S1 and (S2 or Q1), lets the visitor hold S1 and S2 with the mouse and otherwise plays a demo.

Symbol shapes and text places from the app's library (core/resources/library/electrical-basics.csim),
label sizes from core/src/render/SymbolPainter.h and SheetRenderer.cpp, colours from Theme.cpp (dark),
flow from Overlays.cpp. One unit = one grid step (20 px in the app).

Writes docs/assets/images/shared/header-circuit.svg: one layer per state (data-state="<S1 pressed>
<S2 pressed><Q1 on>", e.g. "001" = holding) and the hit areas #stop and #start.
Run: python planning/header/make_header.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "docs/assets/images/shared"

# Theme.cpp, makeDark()
INK, LABEL, DEAD, FILL = "#d7dae0", "#9aa1ad", "#4a505b", "#22262d"
L1, N, ON, LAMP, FLOW = "#c8814a", "#4dabf7", "#51cf66", "#ffd43b", "#ffe066"

LINE = 0.1                    # kLineWidth: 2 px
JUNCTION = 0.2                # kJunctionRadius: 4 px
FLOW_R, FLOW_GAP = 0.13, 0.8  # kFlowRadius 2.6 px, kFlowGap
FLOW_SWING = 4 / (2 * math.pi * 0.5)   # kFlowSpeedAc / omega at kDisplayFrequency 0.5 Hz
MOTOR_TURN = 360 / 380                  # s per turn: rate rule factor 380 deg/s
SPLINE = "0.37 0 0.63 1"                # a sine-like ease
TAG, LABEL_SIZE, TERMINAL, XREF = 1.0, 0.6, 0.72, 0.45   # kTagSize, kLabelSize, kTerminalSize, kCrossReferenceTextSize


def mix(under, over, alpha):          # SymbolPainter tokenColour(): tint over the paper
    a = [int(under[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(over[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * alpha):02x}" for x, y in zip(a, b))


TINT, TINT_LIT = mix(FILL, LAMP, 0.35), mix(FILL, LAMP, 0.9)   # kTintAlpha, kTintLitAlpha

# banner.csim sheet coordinates. Parts stand upright, pins at centre y -2 / +2.
VIEW = (15, 21.5, 42, 10.5)             # x, y, width, height of the strip shown
Y, TOP, BOTTOM = 27, 20, 35             # part centres; the feeds, beyond the edges
X_S1, X_S2, X_HOLD, X_COIL = 19, 25, 29, 35
X_Q1, X_M1, X_P1 = 43, 49, 53

# Every state the self-hold logic can reach: (S1 pressed, S2 pressed, Q1 on)
STATES = [(0, 0, 0), (0, 1, 1), (0, 0, 1), (1, 0, 0), (1, 1, 0)]


def pulse_class(colour):      # every stroke at L1 pulses (see svg())
    return ' class="l"' if colour == L1 else ""


def poly(*points):
    return "M" + "L".join(f"{x:g} {y:g}" for x, y in points)


def wire(points, colour, extra=""):
    return f'<path d="{poly(*points)}" stroke="{colour}"{pulse_class(colour)}{extra}/>'


def line(x1, y1, x2, y2, colour, extra=""):
    return wire([(x1, y1), (x2, y2)], colour, extra)


def dot(x, y, colour):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{JUNCTION}" fill="{colour}" stroke="none"{pulse_class(colour)}/>'


def placed(x, body):
    return f'<g transform="translate({x:g} {Y:g})">{body}</g>'


def text(x, y, t, anchor="start", size=LABEL_SIZE, colour=LABEL, weight=600, extra=""):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" fill="{colour}" stroke="none" '
            f'text-anchor="{anchor}" dominant-baseline="central"{extra}>{t}</text>')


def tag(x, name):             # the device tag, left of the part
    return text(x, 0, "-" + name, "end", TAG)


def terminals(top, bottom, right):   # 0.5 along the lead from the pin, 0.3 beside it
    side, anchor = (0.3, "start") if right else (-0.3, "end")
    return (text(side, -1.5, top, anchor, TERMINAL, weight=400)
            + text(side, 1.5, bottom, anchor, TERMINAL, weight=400))


def leads(colour_in, colour_out, half):
    return line(0, -2, 0, -half, colour_in) + line(0, 2, 0, half, colour_out)


def actuator(stretch, length):  # push button: dashed stem (scaled when pressed) and its bracket
    return (line(-1.2, 0, -1.2 + length * stretch, 0, INK, ' stroke-dasharray="0.15 0.15"')
            + f'<path d="M-0.95 -0.35H-1.2V0.35H-0.95" stroke="{INK}"/>')


def make_contact(closed, colour_in, colour_out, name, pins, button=False):   # NO: the blade turns 28.6 deg
    blade = f'<g transform="rotate({28.6 if closed else 0} 0 0.6)">{line(0, 0.6, -0.6, -0.5, colour_out)}</g>'
    body = leads(colour_in, colour_out, 0.6) + blade + terminals(*pins, right=True)
    if button:
        return body + actuator(1.25 if closed else 1, 0.9) + tag(-1.7, name)
    return body + tag(-1.2, name) + text(-1.2, 1.07, "/1.3", "end", XREF, weight=400)   # where the coil is


def break_button(opened, colour_in, colour_out, name):                       # NC push button
    blade = f'<g transform="rotate({28.6 if opened else 0} 0 0.6)">{line(0, 0.6, 0.5, -0.73, colour_out)}</g>'
    return (leads(colour_in, colour_out, 0.6) + line(0, -0.6, 0.6, -0.6, colour_in) + blade
            + actuator(1.35 if opened else 1, 1.4) + tag(-1.7, name) + terminals("1", "2", right=True))


def coil(on, colour_in):
    return (leads(colour_in, N, 0.5)
            + f'<rect x="-0.8" y="-0.5" width="1.6" height="1" fill="{ON if on else FILL}" stroke="{INK}"/>'
            + tag(-1.4, "Q1") + text(1.4, 1, "230V") + terminals("A1", "A2", right=False))


def lamp(on, colour_in):
    glow = '<circle r="1.56" fill="url(#glow)" stroke="none"/>' if on else ""   # kGlowReach 2.4 radii
    return (leads(colour_in, N, 0.65) + glow
            + f'<circle r="0.65" fill="{TINT_LIT if on else TINT}" stroke="{INK}"/>'
            + line(-0.45, -0.45, 0.45, 0.45, INK) + line(0.45, -0.45, -0.45, 0.45, INK)
            + tag(-1.3, "P1") + terminals("X1", "X2", right=False))


def motor(on, colour_in):
    body = (leads(colour_in, N, 1) + f'<circle r="1" fill="{ON if on else FILL}" stroke="{INK}"/>'
            + text(0, -0.2, "M", "middle", 0.75, INK, 700) + text(0, 0.45, "1~", "middle", 0.5, INK, 400)
            + tag(-1.5, "M1") + terminals("U1", "U2", right=False))
    if on:                            # the arc (start 0, sweep 68.75) is drawn only while on, and turns
        a = math.radians(68.75)
        spin = (f'<animateTransform attributeName="transform" type="rotate" from="0" to="-360" '
                f'dur="{MOTOR_TURN:.3f}s" repeatCount="indefinite"/>')
        body += (f'<g><path d="M1.3 0A1.3 1.3 0 0 0 {1.3 * math.cos(a):.3f} {-1.3 * math.sin(a):.3f}" '
                 f'stroke="{INK}"/>{spin}</g>')
    return body


def flow(start, q1):
    """AC flow dots on every piece that carries current, drawn from L1 to N; they swing back and forth."""
    if not q1:
        return ""
    ctrl = [[(X_S1, TOP), (X_S1, Y - 0.6)], [(X_S1, Y + 0.6), (X_S1, 29), (21, 29), (21, 24), (27, 24), (27, 25)],
            [(27, 25), (X_HOLD, 25), (X_HOLD, Y - 0.6)], [(X_HOLD, Y + 0.6), (X_HOLD, 29), (27, 29)],
            [(27, 29), (27, 30), (31, 30), (31, 24), (X_COIL, 24), (X_COIL, Y - 0.5)], [(X_COIL, Y + 0.5), (X_COIL, BOTTOM)]]
    if start:
        ctrl += [[(27, 25), (X_S2, 25), (X_S2, Y - 0.6)], [(X_S2, Y + 0.6), (X_S2, 29), (27, 29)]]
    load = [[(X_Q1, TOP), (X_Q1, Y - 0.6)], [(X_Q1, Y + 0.6), (X_Q1, 29), (45, 29), (45, 24), (51, 24), (51, 25)],
            [(51, 25), (X_M1, 25), (X_M1, Y - 1)], [(X_M1, Y + 1), (X_M1, 29), (51, 29)],
            [(51, 25), (X_P1, 25), (X_P1, Y - 0.65)], [(X_P1, Y + 0.65), (X_P1, 29), (51, 29)], [(51, 29), (51, BOTTOM)]]
    move = (f'<animate attributeName="stroke-dashoffset" values="{-FLOW_SWING:.3f};{FLOW_SWING:.3f};{-FLOW_SWING:.3f}" '
            f'keyTimes="0;0.5;1" calcMode="spline" keySplines="{SPLINE};{SPLINE}" dur="2s" repeatCount="indefinite"/>')
    return (f'<path d="{"".join(poly(*p) for p in ctrl + load)}" stroke="{FLOW}" stroke-width="{2 * FLOW_R}" '
            f'stroke-linecap="round" stroke-dasharray="0 {FLOW_GAP}">{move}</path>')


def layer(stop, start, q1):
    """Everything that changes between states: switches, parts, the wires behind them, the flow."""
    a = DEAD if stop else L1          # S1 to S2 and the hold contact
    b = L1 if q1 else DEAD            # S2 and the hold contact to the coil; contact 24 to motor and lamp
    return "".join([
        wire([(X_S1, 29), (21, 29), (21, 24), (27, 24), (27, 25)], a), wire([(X_S2, 25), (X_HOLD, 25)], a),
        wire([(X_S2, 29), (X_HOLD, 29)], b), wire([(27, 29), (27, 30), (31, 30), (31, 24), (X_COIL, 24), (X_COIL, 25)], b),
        dot(27, 25, a), dot(27, 29, b),
        wire([(X_Q1, 29), (45, 29), (45, 24), (51, 24), (51, 25)], b), wire([(X_M1, 25), (X_P1, 25)], b),
        dot(51, 25, b),
        placed(X_S1, break_button(stop, L1, a, "S1")),
        placed(X_S2, make_contact(start, a, b, "S2", ("1", "2"), button=True)),
        placed(X_HOLD, make_contact(q1, a, b, "Q1", ("13", "14"))),
        placed(X_COIL, coil(q1, b)),
        placed(X_Q1, make_contact(q1, L1, b, "Q1", ("23", "24"))),
        placed(X_M1, motor(q1, b)), placed(X_P1, lamp(q1, b)),
        flow(start, q1)])


def svg():
    fixed = [line(X_S1, TOP, X_S1, 25, L1), line(X_Q1, TOP, X_Q1, 25, L1),
             line(X_COIL, 29, X_COIL, BOTTOM, N), wire([(X_M1, 29), (X_P1, 29)], N), line(51, 29, 51, BOTTOM, N),
             dot(51, 29, N)]

    # In the app every wire at an AC phase pulses: phaseBrightness(), 0.3..1.0 at 0.5 Hz.
    style = ('<style>.l{animation:pulse 2s ease-in-out infinite}'
             '@keyframes pulse{0%,50%,100%{opacity:.65}25%{opacity:1}75%{opacity:.3}}'
             '@media (prefers-reduced-motion:reduce){.l{animation:none}}'
             '[data-state]{display:none}[data-state].on{display:inline}'
             '.hit{fill:transparent;cursor:pointer;pointer-events:all}</style>\n')
    body = "".join(f'<g data-state="{a}{b}{c}"{" class=\"on\"" if (a, b, c) == (0, 0, 0) else ""}>{layer(a, b, c)}</g>'
                   for a, b, c in STATES)
    hits = "".join(f'<rect id="{i}" class="hit" x="{x - 3.6:g}" y="{Y - 1.3:g}" width="4.4" height="2.6"><title>{t}</title></rect>'
                   for i, x, t in (("stop", X_S1, "Hold to press S1 (stop)"), ("start", X_S2, "Hold to press S2 (start)")))
    x, y, w, h = VIEW
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * 12:g}" height="{h * 12:g}" viewBox="{x} {y} {w} {h}" '
            f'fill="none" stroke-width="{LINE}" stroke-linecap="round" stroke-linejoin="round" '
            f'font-family="Noto Sans, Roboto, Arial, sans-serif">\n'
            f'<!-- Generated by planning/header/make_header.py; edit the script, not this file. -->\n{style}'
            f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{LAMP}" stop-opacity="0.75"/>'
            f'<stop offset="0.4167" stop-color="{LAMP}" stop-opacity="0.75"/>'
            f'<stop offset="0.6208" stop-color="{LAMP}" stop-opacity="0.3"/>'
            f'<stop offset="1" stop-color="{LAMP}" stop-opacity="0"/></radialGradient></defs>\n'
            f'{"".join(fixed)}\n{body}\n{hits}\n</svg>\n')


if __name__ == "__main__":
    (OUT / "header-circuit.svg").write_text(svg(), encoding="utf-8")
    print("written:", OUT / "header-circuit.svg")
