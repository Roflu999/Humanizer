# Humanize Skill Builder

Build a personal writing editor you can take from one AI assistant to another. Start with a few pieces you wrote, get a reusable style guide, then paste it into a fresh chat with the draft you want edited.

**[Open the universal builder prompt](PROMPT.md)** · [See a fictional finished editor](examples/EDITOR.md) · [Optional installable skill](skills/humanize-skill-builder/SKILL.md)

## Start in a chat

1. Open [PROMPT.md](PROMPT.md) and copy the whole text. Paste it into an assistant that can follow written instructions, such as ChatGPT, Claude, Gemini or a local chat model. No installation, Python or API key is required for this workflow.
2. Supply examples you wrote. Label the language and audience of each. Mention anything written by other people. If you send several messages, tell the assistant to wait until you finish.
3. Save the generated editing instructions privately. Copy only the finished editor block into a fresh chat with your next draft. You can also use a persistent instructions field if the tool offers one and the text fits.

For example, when building the guide you could say

> The first two samples are my reports. The last one is a message to a friend. Keep them separate. Leave quoted material out of the analysis. I usually want the smallest edit that solves the problem.

When using the saved editor, try

> Lightly edit the report below. Keep the paragraph order and all the numbers. Leave the conclusion alone.

The builder is for creating or updating the editor. Use the resulting editor for everyday revisions. To refine it later, supply the saved guide alongside a new sample and explain what felt off.

## What carries over

Each guide describes a particular language, audience and purpose. A writer may qualify a measured result in a report and get straight to the invitation in a text. Chat habits stay in casual writing. A single sample supports a provisional guide. Try it on a different piece before relying on it.

The format is portable plain text. How closely an assistant follows it depends on the model and available context. Automatic skill installation and memory are optional. The tool does not train a model or predict detector scores.

## Optional installation for skill-enabled agents

Copy the complete [humanize-skill-builder folder](skills/humanize-skill-builder) into the skills directory supported by your agent. For Codex, the default local path is `~/.codex/skills/humanize-skill-builder/`. The included agents/openai.yaml supplies optional Codex interface metadata. For other tools, use their supported installation method or use the chat prompt above.

Ask the agent to build a personal editing skill from your samples. In Codex you can invoke `$humanize-skill-builder`. The default output includes a standalone EDITOR.md for chat and a SKILL.md with separate reference files for compatible agents.

## Optional Python export

The assistant analyzes writing. The Python script packages reviewed observations from [a JSON profile](examples/fictional.json). It does not call an AI service. From the repository root, use Python 3.9+ with no external dependencies.

```sh
python skills/humanize-skill-builder/scripts/build.py examples/fictional.json ../voice-demo --name demo-humanize --format both
python -m unittest discover -s tests -v
```

| Format | Output |
| --- | --- |
| `prompt` | One self-contained EDITOR.md |
| `skill` | SKILL.md and the references folder |
| `both` (default) | Both outputs in one directory |

Open `../voice-demo/demo-humanize/EDITOR.md` to see the portable instructions. Use a new destination for each run. Existing directories are never overwritten.

## Privacy

The examples in this repository are fictional. Keep samples, private profiles and generated editors outside public repositories. Remove confidential details before sharing writing with a provider. The local script makes no network requests. Chat content is handled by the assistant you choose. Review any generated instructions before using or sharing them.
