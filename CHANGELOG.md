# Changelog

## 0.5.5 - 2026-12-20

### Features

- 4f7e625 splin: plugins: splin: remove-useless-match: add
- 9a665b0 splin: plugins: splin: apply-declare: add
- af9472a splin: plugins: splin: convert-replace-to-traverse: add

### Bug Fixes

- 947be19 splin: babel: remove: keep blank lines and trailing comma

## 0.5.4 - 2026-12-19

### Features

- 92aaa02 plugins: boundaries: calls, file, forbidden

## 0.5.3 - 2026-12-19

### Features

- e596bad splin: plugins: tapify: declare: add

## 0.5.2 - 2026-12-19

### Features

- aa6dba8 splin: plugins: splin: declare: add

## 0.5.1 - 2026-12-18

### Features

- 769da39 plugins: boundaries: public

## 0.5.0 - 2026-12-18

### Features

- bc25e81 splin: plugins: boundaries

## 0.4.4 - 2026-12-18

### Bug Fixes

- d78b682 pyproject: exclude fixture

### Maintenance

- 6e6e87a scripts: release: commit hash

## 0.4.3 - 2026-12-18

### Features

- splin: plugins: tapify: remove-useless-t-end: nested-with

## 0.4.2 - 2026-12-18

### Bug Fixes

- splin: plugins: tapify: add-t-end: report

## 0.4.1 - 2026-12-18

### Features

- plugins: splin: move-t-end-inside-with

### Maintenance

- splin: actions: lint ☘️

## 0.4.0 - 2026-12-18

### Features

- plugins: splin: add-traverse-args: add
- plugins: splin: apply-remove: add
- plugins: apply-fixture-name-to-message
- plugins: add-path-arg-to-visitors

## 0.3.3 - 2026-12-17

### Features

- plugins: splin: add_path_arg_to_fix: add

## 0.3.2 - 2026-12-17

### Features

- compare: tests: call compare with source, as @putout/compare
- plugins: add_path_arg_to_filter: migrate to includer, add exclude, remove is_without_params
- compare: add star parameter slots
- plugins: add_path_arg_to_filter: add

## 0.3.1 - 2026-12-17

### Features

- plugins: remove_useless_comments: exclude technical

### Bug Fixes

- formatters: progress_bar

## 0.3.0 - 2026-12-17

### Features

- plugin: remove-useless-comments: move out from splin
- plugins: splin: add-push-arg
- plugins: splin: check-match
- plugins: splin: add-path-arg-to-match
- splin: operator: add_args
- plugins: splin: shorten-path-get
- plugins: splin: includer
- plugins: splin: convert-report-to-function, convert-match-to-function, convert-replace-to-function

### Bug Fixes

- plugins: splin: check-match: types
- plugins: splin: add-push-arg: lint
- splin: babel: replace: keep the blank lines before a replaced statement

## 0.2.1 - 2026-12-17

### Features

- splin: tapify: move to the test extra

## 0.2.0 - 2026-12-17

### Features

- splin: compare: __args: give the list of arguments to the replacement
- plugins: tapify: add-args
- plugins: tapify: convert-match-regexp-to-string
- plugins: tapify: convert-ok-to-match
- plugins: tapify: convert-ok-to-pass

### Bug Fixes

- formatters: memory: coverage: split rss by platform
- formatters: memory: windows: rss without the resource module

## 0.1.7 - 2026-12-17

### Bug Fixes

- formatters: memory: cover the rss fallback and the bar off
- splin: babel: import libcst.matchers lazily
- splin: runner: fix: check once, fix only the rules with places
- splin: compare: compile a template once
- splin: plugins: tapify: remove-useless-prefix: scan only a module with the import
- formatters: memory: heap: opt-in with SPLIN_FORMATTER_MEMORY_HEAP
- formatters: memory

### Maintenance

- poe: memory
- splin: actions: lint ☘️

## 0.1.6 - 2026-12-17

### Features

- splint: plugins: reports: align to 🐊
- plugins: tapify: remove-only: report
- splin: test: report: string

### Bug Fixes

- splin: plugins: tapify: remove-default-messages: report
- splin: plugins: tapify: remove-default-messages: simplify

### Maintenance

- splin: actions: lint ☘️
- splin: actions: lint ☘️
- splin: quotes: double -> single
- poe: update

## 0.1.5 - 2026-12-17

### Bug Fixes

- formatters: progress_bar: fixed size of the bar

## 0.1.4 - 2026-12-17

### Features

- splin: fix: enable by default in library mode

### Bug Fixes

- __main__: capture stdout of the version spec
- formatters: progress_bar: erase the rest of the line on redraw
- formatters: progress_bar: erase the rest of the line on redraw

### Maintenance

- uv.lock: remove, always install latest deps
- update deps
- update deps

## 0.1.3 - 2026-12-17

### Features

- runner: apply fix just after plugins fix, so next plugin work with updated ast

## 0.1.2 - 2026-12-17

### Features

- plugins: tapify: add-t-end: Includer -> Replacer
- plugins: tapify: add-t-end: Traverser -> Includer
- plugins: tapify: convert_no_error_to_not_ok: remove

### Maintenance

- configs

## 0.1.1 - 2026-12-17

### Features

- get_template_values: move out from babel
- splin: get_template_values
- splin: plugins: extract_result_from_assertions: improve
- splin: configs: improve
- splin: apply short name
- splin: plugins: tapify: remove useless apply-dedent

### Tests

- splin: rm unused
- plugins: improve

### Maintenance

- splin: actions: lint ☘️

## 0.1.0 - 2026-12-16

### Features

- splin: formatters
- splin: plugins: tapify: add-t-end
- splin: plugins: tapify: remove_useless_t_end
- splin: plugins: tapify: remove-useless-condition
- splin: plugin-tapify: add
- splin: add

### Tests

- coverage
- coverage

### Maintenance

- release
