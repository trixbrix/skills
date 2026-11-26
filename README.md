<img src="docs/readme/banner.svg" alt="TrixBrix skills: a BlueBrick layout in, a ready TrixBrix cart out, for Claude, Codex, Cursor and any agent with MCP. Beside it the shop's layout tool on trixbrix.eu showing an oval with two curved switches drawn in colour, and its cart: four products for 74,46 euro." width="100%">

Skills that let an AI agent buy LEGO-compatible train track from [TrixBrix](https://trixbrix.eu) for you. Plan a
layout in [BlueBrick](https://bluebrick.lswproject.com) with the TrixBrix library, hand the `.bbm` file to your agent,
and it gives you back one link: the TrixBrix shop with your layout drawn, priced and ready for the cart. There you tick
off the track you already have and check out.

## Install in Claude Code

```text
/plugin marketplace add trixbrix/skills
/plugin install trixbrix@trixbrix
```

This adds the skill and the TrixBrix MCP server (`https://trixbrix.eu/api/mcp`). Then ask, with your file attached:
"What does this layout cost at TrixBrix? Give me the link to buy it."

## Other agents

- **Any agent that reads Agent Skills** (Codex, Cursor, Copilot, Gemini CLI): copy
  `skills/trixbrix-layout-to-cart` into its skills folder.
- **Any agent with MCP**: add the server `https://trixbrix.eu/api/mcp` (Streamable HTTP, no login).
- **No skills, no MCP**: the agent can read the [API documentation](https://trixbrix.eu/api) and call it with curl.

## Skills

| Skill | What it does |
|---|---|
| [trixbrix-layout-to-cart](skills/trixbrix-layout-to-cart/SKILL.md) | A `.bbm` layout to a link to the shop's layout tool with the layout loaded, plus what it costs and what it leaves out (LEGO's own track, parts not sold now) |

## What is missing

- Layouts from editors that do not save `.bbm` files: a parts-list API is planned, not built yet.
- Drawing the plan and its price inside the chat (MCP Apps): the agent gives a link for now.
- A licence for this repository.

## For editors and developers

- Editors of train layouts can add a "Buy at TrixBrix" button with the same API, and a partner key credits the
  orders it brings: [trixbrix.eu/api](https://trixbrix.eu/api).
- The contract: [openapi.json](https://trixbrix.eu/api/openapi.json). Machine-readable list:
  [/.well-known/api-catalog](https://trixbrix.eu/.well-known/api-catalog).
- The skill's source is the shop's `config/api/skills`; this repository carries the same file and the plugin around it.
