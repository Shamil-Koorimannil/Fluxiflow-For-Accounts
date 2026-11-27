# frontend/AGENTS.md

Applies to everything under `frontend/`. Root `AGENTS.md` still applies.

## Layout
```
frontend/src/
  api/generated/      # orval output. DO NOT EDIT. Run `make openapi`
  components/         # design system only (Button, DataTable, MoneyInput, ...)
  features/<module>/  # pages, hooks, forms per module (sales, purchases, banking, reports, settings, ...)
  layouts/            # app shell, nav, filter bar
  lib/                # formatting, money display, dates, url-state
  routes/
```

## Rules
- TypeScript strict, no `any`. Server state via TanStack Query hooks from the generated client. Forms via React Hook Form + Zod.
- Money values arrive as decimal strings. Format with `lib/money`. Never do money arithmetic with JS floats; totals shown to users come from the backend.
- Use only design-system components. If one is missing, add it to `components/` (accessible, documented), then use it.
- Global filters (brand, department, period, display currency) live in the URL and the filter bar. Reuse `useGlobalFilters()`.
- Copy must follow the glossary in `docs/03-ux-principles.md`. Strings go through the i18n helper.
- Keyboard accessible, visible focus, labelled inputs, color is never the only signal.
- Each primary form must hit the UX targets. Add a Playwright flow test asserting step count where the task says so.
- Loading: skeletons, not spinners. Errors: inline and actionable. Mutations: optimistic where safe, with an undo toast.
