---
title: "AI assistant"
description: "The AI assistant feature: ask about your project or let the assistant build and test a circuit, and decide what stays. Needs a free license file."
---

# AI assistant

Describe the circuit you want, and the assistant places the parts, wires them, runs the check and tests the circuit in a private simulation. Or ask why K1 does not stay on, and it reads your project and answers. You see every change first and decide whether it stays.

<figure markdown="span">
  ![The AI assistant builds a self-holding contactor circuit from a prompt; the change is previewed, accepted and the circuit runs](../assets/media/light/home-ai.gif){ width="800" }
</figure>

## At a glance

- **One chat per editor**: all sheets of a project (Electrical, Logic, PLC) share one chat. A scene, an assembly, a part, a frame or a library tab has its own chat. The chat follows every tab change, so it always talks about the tab in front.
- **In every editor**: the ribbon's **Tools** tab has the **AI** group.
- **Ask about your project**: the assistant reads the netlist and the check messages and explains. When it names a part, it can open the sheet and make the part pulse.
- **Let it build**: with **May edit** (the mode switch in the chat header) it places, connects and changes parts, adds sheets and can control your simulation.
- **You stay in control**: all its changes form one AI edit. Added parts are outlined in green, changed ones in blue, removed ones dashed. **Accept** keeps them as one undo step, **Reject** puts the project back exactly as before.
- **It asks first**: before it deletes something that was already there, starts a new project or starts or stops your simulation.
- **Private simulation**: it tests on a copy of your project. Your own simulation and undo history are not touched.
- **Restore points**: before each AI edit, Circuit Simulator saves a restore point of your project.
- **Your choice of provider**: Ollama (local models on your computer), a Claude subscription (Claude Code login), or an OpenAI-compatible server.
- **Privacy**: off by default. With Ollama or a server on `localhost`, nothing leaves your computer. API keys are never sent; of your files it reads only the project files in the project's folder.

<div class="feature-row" markdown>
<div class="feature-text" markdown>

### What you can do with it

Have it draft a motor self-holding circuit from one sentence, find out why a circuit does not work, or let it do repetitive work with a short script that you approve first.

</div>
<figure class="feature-media" markdown="span">
  ![The AI edit bar with the overlay](../assets/media/light/ai-edit-bar.png){ width="600" }
</figure>
</div>

### Who it is for

- **Students** who want a circuit explained step by step.
- **Teachers** who prepare exercises and examples faster.
- **Anyone** who wants a first draft of a circuit to check and improve.

## Learn more

- [Working with the AI assistant](../app/ai-assistant.md)
- [AI tools reference](../reference/ai-tools.md)

## How to get it

The AI assistant needs a license file with the **AI** feature. **It costs nothing** (price *No charge*). In the app, open **Help › License...**, click **Request a License...**, then activate the license there. See [Features](index.md#how-to-get-a-license) for the steps.

**Tools › AI Assistant...** sets the assistant up in one guided pass: the license, the provider with **Test Connection**, the mode, then the chat opens.
