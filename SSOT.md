# SSOT.md

> Single Source of Truth for Codex and other coding agents working on this repository.

## 0. Document authority

This file is the canonical definition of the project.

If README, comments, generated plans, issues, pull requests, or agent suggestions conflict with this file, **this file wins**.

All coding agents must treat this file as the highest-priority implementation guide until it is intentionally updated.

---

## 1. Project identity

- **Repository name**: `foodservice-kpi-mcp-server`
- **GitHub owner**: `toshiya-shimada`
- **License**: MIT
- **Project type**: Open-source MCP server for foodservice KPI calculations and basic business simulations
- **Primary language**: Python
- **Primary audience**:
  - Small and medium-sized foodservice operators
  - Store managers
  - Back-office staff handling simple financial checks
  - Developers integrating restaurant KPI tools into AI workflows

This repository is a **public OSS project** and must be designed accordingly.

Everything in this repository must remain:
- public-repo friendly
- inspectable
- portable
- extendable
- safe to expose under the `toshiya-shimada` GitHub account

---

## 2. North Star

This project exists to make foodservice management intelligence more accessible, inspectable, and reusable.

Small and medium-sized foodservice businesses often rely on:
- spreadsheet folklore
- fragmented rules of thumb
- tacit knowledge trapped in a few people
- expensive or inaccessible advisory support

This repository aims to reduce that gap.

The short-term goal is not merely to calculate ratios.

The long-term goal is to build an open, auditable, agent-compatible operational intelligence layer for foodservice businesses.

In plain terms:
- operators should be able to ask practical management questions
- AI agents should be able to answer through explicit calculations
- assumptions should remain visible
- formulas should remain testable
- outputs should remain reusable across tools and workflows
- smaller businesses should not need enterprise software budgets for basic decision support

This project is a small but serious attempt to turn management know-how into public infrastructure.

---

## 3. Mission

This repository provides a lightweight, practical MCP server that helps foodservice businesses calculate and simulate core management KPIs in a simple and reproducible way.

The goal is **not** to build:
- a full ERP
- a POS platform
- a payroll system
- an accounting suite
- a dashboard SaaS
- a consulting service

The goal **is** to expose common restaurant KPI calculations and simulations as clean, reusable tools for AI agents and developers.

---

## 4. Why this project matters

Foodservice businesses often operate on thin margins.

A small error in:
- food cost
- labor planning
- pricing assumptions
- rent burden
- fixed cost allocation
- sales assumptions

can materially change whether a business remains healthy.

Yet many smaller operators still answer critical questions with:
- intuition only
- ad hoc spreadsheets
- inconsistent definitions
- poor auditability
- limited access to technical tooling

This project matters because it lowers the cost of structured thinking.

It turns vague questions like:
- “Are we actually making money?”
- “How high is our FL ratio?”
- “Can we afford this staffing level?”
- “How much sales do we need to break even?”
- “What happens if wages rise?”
- “What happens if customer traffic drops?”

into transparent calculations that both humans and AI agents can inspect.

---

## 5. Social contribution thesis

The social value of this project is practical rather than abstract.

It contributes by helping smaller foodservice businesses:
- understand their numbers earlier
- reduce avoidable operational mistakes
- communicate assumptions more clearly
- reduce dependence on opaque spreadsheet logic
- reuse management knowledge through open tools
- access structured support without large IT budgets

This repository will not “save the industry”.

But it can do something concrete:
it can make basic restaurant decision support more open, legible, and accessible.

That is a meaningful form of social contribution.

---

## 6. Product positioning

This project should be:
- niche
- practical
- developer-friendly
- foodservice-focused
- auditable
- modular
- agent-friendly

This project should feel like:
- a reliable toolbelt for foodservice KPI calculations
- a clean public Python repository
- a credible example of a domain-focused MCP server

This project should **not** feel like:
- a vague “AI for business” demo
- generic hospitality buzzwordware
- a sales pitch
- a proprietary consulting framework
- a client-specific internal tool
- a spreadsheet dump wrapped in MCP
- an overbuilt platform pretending to be infrastructure

---

## 7. Public communication rules

Because this repository is published under the public GitHub account `toshiya-shimada`, all public-facing content must follow these rules.

### Required tone
- professional
- calm
- technically clear
- modest
- explicit about scope and limitations

### Forbidden tone
- emotional grievance
- cynical business commentary
- overclaiming business impact
- passive-aggressive maintainer language
- hidden client context
- “AI will optimize everything” hype

### Practical implication
Do **not** write text that implies:
- private business disputes
- resentment toward specific stakeholders
- unpaid custom support obligations
- hidden consulting expectations
- proprietary insider knowledge not fit for a public repo

Public docs must communicate healthy boundaries:
- this is OSS
- issues and pull requests are the primary collaboration channels
- feature requests are welcome but not guaranteed
- the repository does not provide accounting, tax, legal, labor, or compliance advice

---

## 8. Core philosophy

This repository exists to make useful calculations available in a reusable, inspectable form.

That means:
- keep formulas explicit
- keep assumptions visible
- keep scope tight
- keep interfaces stable
- keep the implementation boring in a good way
- optimize for clarity, trust, and reuse

The value of this project is **clarity and usability**, not novelty theater.

---

## 9. Non-goals

The following are explicitly out of scope for v0.1 unless this SSOT is intentionally updated:

- Full POS integration
- Full accounting software lock-in
- Payroll system integration
- Inventory management platform
- Multi-tenant SaaS backend
- Dashboard web application
- Authentication / billing / subscription features
- Region-by-region tax logic
- Legal, tax, labor, or compliance judgment
- Replacing human bookkeeping or accounting review
- Highly customized consulting logic for a specific client
- Customer-specific rules hidden in generic names
- Auto-generated “business advice” without explicit formulas
- A giant monolithic “analyze everything” tool

This project must stay focused on **calculation tools** and **small business simulations**.

---

## 10. Success criteria

This project is successful if:
- a foodservice operator can understand a decision faster
- a developer can integrate it into an AI workflow with minimal friction
- formulas are clear enough to audit
- assumptions are explicit enough to challenge
- outputs are stable enough to reuse
- contributors can extend it without breaking the mental model
- a small business gains practical value without being forced into a closed platform

This project is **not** judged by:
- hype
- branding
- vague AI positioning
- raw feature count
- superficial demo quality

It is judged by:
- clarity
- usefulness
- trustworthiness
- composability
- auditability

---

## 11. v0.1 scope

The first public release must stay intentionally small and polished.

### In-scope tools
1. `calculate_fl_ratio`
2. `calculate_flr_ratio`
3. `calculate_flaro_ratio`
4. `calculate_break_even_sales`
5. `simulate_labor_cost_ratio`
6. `simulate_sales_from_basic_assumptions`
7. `generate_simple_pl`

---

## 12. Tool definitions

### 12.1 `calculate_fl_ratio`

Compute FL ratio from:
- `sales`
- `food_cost`
- `labor_cost`

Returns:
- `fl_ratio`
- `food_cost_ratio`
- `labor_cost_ratio`
- `total_fl_cost`
- `summary`
- `warnings`

Formula:
`fl_ratio = (food_cost + labor_cost) / sales`

---

### 12.2 `calculate_flr_ratio`

Compute FLR ratio from:
- `sales`
- `food_cost`
- `labor_cost`
- `rent_cost`

Returns:
- `flr_ratio`
- `food_cost_ratio`
- `labor_cost_ratio`
- `rent_cost_ratio`
- `total_flr_cost`
- `summary`
- `warnings`

Formula:
`flr_ratio = (food_cost + labor_cost + rent_cost) / sales`

---

### 12.3 `calculate_flaro_ratio`

Compute a broader operating-cost ratio from:
- `sales`
- `food_cost`
- `labor_cost`
- `rent_cost`
- `other_operating_cost`

Returns:
- `flaro_ratio`
- `food_cost_ratio`
- `labor_cost_ratio`
- `rent_cost_ratio`
- `other_operating_cost_ratio`
- `total_operating_cost`
- `operating_margin_before_non_operating_items`
- `summary`
- `warnings`

Formula:
`flaro_ratio = (food_cost + labor_cost + rent_cost + other_operating_cost) / sales`

---

### 12.4 `calculate_break_even_sales`

Estimate break-even sales from:
- `fixed_costs`
- `variable_cost_ratio`

Returns:
- `break_even_sales`
- `contribution_margin_ratio`
- `summary`
- `warnings`

Formulas:
- `contribution_margin_ratio = 1 - variable_cost_ratio`
- `break_even_sales = fixed_costs / contribution_margin_ratio`

---

### 12.5 `simulate_labor_cost_ratio`

Estimate labor cost ratio from:
- `hourly_wage`
- `staff_count`
- `shift_hours`
- `expected_sales`

Returns:
- `total_labor_cost`
- `labor_cost_ratio`
- `assumption_summary`
- `warnings`

Formulas:
- `total_labor_cost = hourly_wage * staff_count * shift_hours`
- `labor_cost_ratio = total_labor_cost / expected_sales`

---

### 12.6 `simulate_sales_from_basic_assumptions`

Estimate sales from:
- `customer_count`
- `average_spend_per_customer`
- `operating_days`

Optional future inputs:
- `seat_count`
- `turnover_rate`
- `daypart_mix`
- `breakfast_uptake_rate`

Returns:
- `estimated_sales`
- `assumption_summary`
- `warnings`

Formula:
`estimated_sales = customer_count * average_spend_per_customer * operating_days`

---

### 12.7 `generate_simple_pl`

Generate a lightweight restaurant P/L summary from:
- `sales`
- `food_cost`
- `labor_cost`
- `rent_cost`
- `other_operating_cost`

Returns:
- `sales`
- `gross_profit`
- `gross_margin_ratio`
- `operating_profit`
- `operating_margin_ratio`
- `ratio_summary`
- `summary`
- `warnings`

Suggested formulas:
- `gross_profit = sales - food_cost`
- `gross_margin_ratio = gross_profit / sales`
- `operating_profit = sales - food_cost - labor_cost - rent_cost - other_operating_cost`
- `operating_margin_ratio = operating_profit / sales`

---

## 13. Deferred scope

These features are valid but must not be included in v0.1 unless intentionally reprioritized:

- Menu-level cost analysis
- Category-level cost analysis
- Budget vs actual variance analysis
- ABC analysis
- Staffing optimization by expected traffic
- Daily/monthly trend aggregation
- CSV import helpers
- Spreadsheet export
- Benchmarks by restaurant type
- Multi-store comparisons
- Automatic bookkeeping sync
- Scenario comparison dashboards
- Industry template packs
- External API adapters as required dependencies

These belong to **v0.2+**, not v0.1.

---

## 14. Domain principles

### 14.1 Simplicity over false precision
Do not pretend precision that the input data does not support.

### 14.2 Clear formulas
Every formula must be easy to inspect in code and easy to explain in documentation.

### 14.3 Small composable tools
Prefer multiple focused tools over one large “analyze everything” tool.

### 14.4 Explicit assumptions
Every simulation tool must expose its assumptions in the output.

### 14.5 Safe failure
Invalid or contradictory inputs must return helpful validation errors.

### 14.6 Foodservice-first language
Use foodservice terminology when useful, but define terms clearly enough for non-experts.

### 14.7 Vendor-neutral core
Core formulas, schemas, and MCP tools must not depend on a specific accounting, payroll, or sales platform.

### 14.8 Adapter-friendly design
External systems may be integrated later through thin adapters, but domain logic must remain reusable without them.

### 14.9 Auditability over magic
Outputs must remain traceable to explicit inputs and formulas.

### 14.10 Stable primitives first
Before adding “intelligence”, make the primitives correct, documented, and testable.

---

## 15. Integration policy

### 15.1 v0.1 rule
The project must be fully usable **without any external SaaS dependency**.

### 15.2 Future external integrations
Optional adapters may be added later for:
- freee Accounting API
- freee Sales API
- CSV-based accounting exports
- spreadsheet imports

### 15.3 Integration design rule
External integration code must:
- live outside core formula modules
- not rewrite core domain semantics
- not require API credentials for basic use
- fail gracefully when credentials or remote data are unavailable
- keep mapping logic explicit

### 15.4 No hidden vendor coupling
No tool name, schema name, or core output field may assume a specific SaaS vendor.

Bad:
- `calculate_freee_profit`

Good:
- `generate_simple_pl`

### 15.5 Experimental integration rule
Any external adapter added before v1.0 must be clearly marked experimental unless fully tested, documented, and stable.

---

## 16. Technical decisions

### Confirmed
- Language: Python
- Protocol: MCP
- License: MIT
- Packaging: `pyproject.toml`
- Testing: `pytest`
- Linting/formatting: `ruff`
- Type hints: required for public functions
- Default transport for local development: `stdio`

### Preferred implementation direction
- Keep business logic pure and framework-independent
- Keep MCP bindings thin
- Separate domain logic from transport/server code
- Avoid unnecessary infrastructure
- Use stable, explicit schemas
- Design external integrations as optional adapters, not hard dependencies
- Default to local-first developer experience

### Avoid
- unnecessary async complexity
- premature microservice decomposition
- framework-heavy architecture
- hidden magic in tool registration
- mixing formulas with presentation logic
- undocumented environment-variable sprawl

---

## 17. Repository structure

The repository should start with this structure:

```text
foodservice-kpi-mcp-server/
├─ SSOT.md
├─ README.md
├─ LICENSE
├─ pyproject.toml
├─ .gitignore
├─ .env.example
├─ src/
│  └─ foodservice_kpi_mcp/
│     ├─ __init__.py
│     ├─ server.py
│     ├─ config.py
│     ├─ domain/
│     │  ├─ __init__.py
│     │  ├─ fl.py
│     │  ├─ break_even.py
│     │  ├─ labor.py
│     │  ├─ sales.py
│     │  └─ pl.py
│     ├─ schemas/
│     │  ├─ __init__.py
│     │  ├─ common.py
│     │  ├─ inputs.py
│     │  └─ outputs.py
│     ├─ tools/
│     │  ├─ __init__.py
│     │  ├─ fl_tools.py
│     │  ├─ break_even_tools.py
│     │  ├─ labor_tools.py
│     │  ├─ sales_tools.py
│     │  └─ pl_tools.py
│     └─ integrations/
│        ├─ __init__.py
│        └─ freee/
│           ├─ __init__.py
│           ├─ client.py
│           ├─ models.py
│           └─ mapper.py
├─ tests/
│  ├─ test_fl.py
│  ├─ test_break_even.py
│  ├─ test_labor.py
│  ├─ test_sales.py
│  └─ test_pl.py
├─ examples/
│  ├─ sample_inputs.json
│  ├─ sample_outputs.json
│  └─ freee_mapping_example.json
└─ docs/
   ├─ formulas.md
   ├─ architecture.md
   └─ integrations.md
```
