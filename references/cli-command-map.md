# Obsidian CLI Command Map

Reference source: https://obsidian.md/help/cli

## Invocation

- Single command: `obsidian help`, `obsidian read`, `obsidian search query="meeting notes"`.
- TUI: run `obsidian`, then enter commands interactively.
- Target a vault with `vault=<name-or-id>` before the command: `obsidian vault=Notes search query=test`.
- Parameters use `key=value`. Boolean flags are bare words, such as `open`, `overwrite`, `todo`, or `verbose`.
- If a command supports output formats, prefer `format=json`, `format=csv`, or `format=tsv` for automation.
- Add raw `--copy` to copy command output to the clipboard.

## Targeting Files

- `path=<path>` uses the exact path from the vault root, such as `Projects/Plan.md`.
- `file=<name>` resolves like an Obsidian wikilink and can omit the folder and extension when unambiguous.
- When neither `file` nor `path` is supplied, many commands operate on the active file.

## Command Groups

### General And Vaults

- `help [command]`: list commands or show command help.
- `version`: show Obsidian version.
- `reload`, `restart`: reload or restart the app.
- `vault`: show current vault information.
- `vaults`: list known vaults. Add `verbose` for paths or `total` for count.

### Files And Folders

- `files`: list files. Parameters: `folder`, `ext`, `total`.
- `folders`: list folders. Parameters: `folder`, `total`.
- `file`: show file info. Parameters: `file`, `path`.
- `read`: read file contents. Parameters: `file`, `path`.
- `create`: create a file. Parameters: `name`, `path`, `content`, `template`; flags: `overwrite`, `open`, `newtab`.
- `append`, `prepend`: add content. Parameters: `file`, `path`, `content`; flag: `inline`.
- `move`: move or rename. Parameters: `file`, `path`, `to`.
- `rename`: rename while preserving extension. Parameters: `file`, `path`, `name`.
- `delete`: delete to trash by default. Parameters: `file`, `path`; flag: `permanent`.

### Search And Structure

- `search`: search vault text. Parameters: `query`, `path`, `limit`, `format`; flags: `total`, `case`.
- `search:context`: search with grep-style line context. Parameters: `query`, `path`, `limit`, `format`; flag: `case`.
- `outline`: show headings. Parameters: `file`, `path`, `format`; flag: `total`.
- `wordcount`: count words and characters. Parameters: `file`, `path`; flags: `words`, `characters`.

### Daily Notes

- `daily`: open the daily note. Parameter: `paneType`.
- `daily:path`: print the expected daily note path.
- `daily:read`: read daily note content.
- `daily:append`, `daily:prepend`: add content. Parameter: `content`; flags: `inline`, `open`.

### Links

- `backlinks`: list backlinks. Parameters: `file`, `path`, `format`; flags: `counts`, `total`.
- `links`: list outgoing links. Parameters: `file`, `path`; flag: `total`.
- `unresolved`: list unresolved links. Parameters: `format`; flags: `counts`, `verbose`, `total`.
- `orphans`, `deadends`: list notes without incoming or outgoing links. Flag: `total`.

### Properties, Tags, And Tasks

- `properties`: list properties. Parameters: `file`, `path`, `name`, `sort`, `format`; flags: `active`, `counts`, `total`.
- `property:read`: read one property. Parameters: `name`, `file`, `path`.
- `property:set`: set one property. Parameters: `name`, `value`, `type`, `file`, `path`.
- `property:remove`: remove one property. Parameters: `name`, `file`, `path`.
- `tags`: list tags. Parameters: `file`, `path`, `sort`, `format`; flags: `active`, `counts`, `total`.
- `tag`: show one tag. Parameter: `name`; flags: `verbose`, `total`.
- `tasks`: list tasks. Parameters: `file`, `path`, `status`, `format`; flags: `active`, `daily`, `done`, `todo`, `verbose`, `total`.
- `task`: show or update a task. Parameters: `ref`, `file`, `path`, `line`, `status`; flags: `daily`, `done`, `todo`, `toggle`.

### Templates, Workspace, And UI

- `templates`: list templates. Flag: `total`.
- `template:read`: read a template. Parameters: `name`, `title`; flag: `resolve`.
- `template:insert`: insert a template into the active file. Parameter: `name`.
- `workspace`: show workspace tree. Flag: `ids`.
- `workspaces`: list saved workspaces. Flag: `total`.
- `workspace:save`, `workspace:load`, `workspace:delete`: manage saved workspaces. Parameter: `name`.
- `tabs`: list tabs. Flag: `ids`.
- `tab:open`: open a tab. Parameters: `group`, `file`, `view`.
- `recents`: list recently opened files. Flag: `total`.

### Plugins, Themes, Publish, And Sync

- `plugins`, `plugins:enabled`: list plugins. Parameters: `filter`, `format`; flags: `versions`.
- `plugin`, `plugin:enable`, `plugin:disable`, `plugin:install`, `plugin:uninstall`, `plugin:reload`: manage plugins by `id`.
- `themes`, `theme`, `theme:set`, `theme:install`, `theme:uninstall`: inspect or manage themes.
- `snippets`, `snippets:enabled`, `snippet:enable`, `snippet:disable`: manage CSS snippets by `name`.
- `publish:site`, `publish:list`, `publish:status`, `publish:add`, `publish:remove`, `publish:open`: manage Obsidian Publish.
- `sync`, `sync:status`, `sync:history`, `sync:read`, `sync:restore`, `sync:open`, `sync:deleted`: manage or inspect Obsidian Sync.

### Developer Commands

- `devtools`: toggle Electron dev tools.
- `dev:debug`: attach or detach Chrome DevTools Protocol debugger with `on` or `off`.
- `dev:cdp`: run a Chrome DevTools Protocol command. Parameters: `method`, `params`.
- `dev:errors`: show or clear captured JavaScript errors.
- `dev:console`: show or clear console messages. Parameters: `limit`, `level`; flag: `clear`.
- `dev:css`: inspect CSS. Parameters: `selector`, `prop`.
- `dev:dom`: query DOM. Parameters: `selector`, `attr`, `css`; flags: `text`, `inner`, `all`, `total`.
- `dev:screenshot`: take a screenshot. Parameter: `path`.
- `eval`: execute JavaScript in Obsidian. Parameter: `code`.
