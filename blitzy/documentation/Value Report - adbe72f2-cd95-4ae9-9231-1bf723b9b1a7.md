# 1. Value Delivered

Your team can now print the welcome line — `Welcome to Blitzy`, spelled the way you wrote it — with a Python 3 interpreter and nothing else: no package to install, no configuration to supply, no input to pass in. It does one job in the smallest way the language allows, so a newcomer reads it at a glance, runs it to confirm a Python interpreter is present and working, and keeps it as a first working example on a fresh checkout or an unfamiliar machine.

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "layout": "dagre", "htmlLabels": true, "flowchart": {"theme": "base", "look": "classic", "htmlLabels": true, "padding": 3, "nodeSpacing": 16, "rankSpacing": 22, "diagramPadding": 2, "wrappingWidth": 200}, "themeVariables": {"fontSize": "15px", "primaryColor": "#F4F1FE", "primaryTextColor": "#333333", "primaryBorderColor": "#F4F1FE", "lineColor": "#5B39F3"}, "themeCSS": ".nodeLabel { display: block; box-sizing: border-box; width: 172px; padding: 10px 0 } .nodeLabel b { display: block; font-size: 28px; line-height: 34px; font-weight: 600; color: #5B39F3 }"}}%%
flowchart LR
    tile0["<b>3</b>engineer-hours"] ~~~ tile1["<b>$300</b>cost avoided"] ~~~ tile2["<b>2 hours</b>Blitzy run time"]
```

**Who the work holds, and for how long.** One block is one engineer for one calendar day.

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "gantt": {"displayMode": "compact", "useWidth": 600, "barHeight": 16, "barGap": 0, "topPadding": 28, "leftPadding": 184, "rightPadding": 28, "gridLineStartPadding": 4, "fontSize": 15, "sectionFontSize": 15, "topAxis": true}, "themeVariables": {"taskBkgColor": "#2D1C77", "activeTaskBkgColor": "#5B39F3", "taskTextOutsideColor": "#333333", "taskTextDarkColor": "#333333", "sectionBkgColor": "#FFFFFF", "altSectionBkgColor": "#FFFFFF", "sectionBkgColor2": "#FFFFFF", "titleColor": "#333333", "textColor": "#666666"}, "themeCSS": ".task { stroke: #FFFFFF; stroke-width: 2px; rx: 3px } .active0 { stroke-width: 0 } .taskText, .taskTextOutsideRight, .taskTextOutsideLeft, .grid .tick, .grid ~ .grid .domain { display: none } .grid .domain { display: block; stroke: #FFFFFF; stroke-width: 3000px } .grid ~ .grid .tick { display: block } .grid .tick line { stroke: #E4DEFD } .grid .tick text { font-size: 12px; transform: translateY(-5px) } .activeText0 { display: block } .activeText0:not(.taskTextOutsideRight) { fill: #FFFFFF !important } .sectionTitle0 { transform: translateX(-10px) } .task1 { transform: translateY(8px) } .task2 { transform: translateY(16px) } .task3 { transform: translateY(24px) } .sectionTitle1 { transform: translate(-10px, 8px) } .sectionTitle2 { transform: translate(-10px, 16px) } .sectionTitle3 { transform: translate(-10px, 24px) }"}}%%
gantt
    dateFormat YYYY-MM-DD
    axisFormat Day %-d
    tickInterval 1day
    weekday monday
    todayMarker off
    section Blitzy, 0.1 days
    none of your engineers :active, 2001-01-01, 2.3h
    section 1 engineer, 0.5 days
    held :2001-01-01, 11.9h
```

That is work your own engineers did not have to take on. One of them would have spent 0.4 working days producing it, with the testing and review that go with it; instead that engineer stayed on the work already waiting for them while this was built and checked.

A team with other work in flight gains more than those 0.4 working days: a request built to the plan it was written to and verified before it reached them, with nobody pulled off what they were doing to deliver it.

# 2. What You Can Do Now

Everything this delivery gives you comes down to one ability your people now have: your welcome line prints, spelled exactly as you supplied it, from a Python 3 interpreter and with nothing to set up first.

**Completed hours by capability.**

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "xyChart": {"width": 600, "height": 38, "showDataLabel": true, "showDataLabelOutsideBar": true, "plotReservedSpacePercent": 45, "xAxis": {"labelFontSize": 15, "labelPadding": 8, "showTick": false, "axisLineWidth": 1}, "yAxis": {"showLabel": false, "showTick": false, "showTitle": false, "showAxisLine": false}}, "themeVariables": {"xyChart": {"backgroundColor": "#FFFFFF", "plotColorPalette": "#5B39F3", "xAxisLabelColor": "#333333", "xAxisLineColor": "#C9C2E8", "dataLabelColor": "#333333"}}, "themeCSS": ".left-axis text { font-size-adjust: 0.52 } .bar-plot-0 text { font-size: 15px; font-weight: 600 } .bar-plot-0 rect { rx: 2px }"}}%%
xychart-beta horizontal
    x-axis ["Print the welcome line with Python 3"]
    y-axis 0 --> 4
    bar [3]
```

That ability rests on 3 hours of engineering work your own team did not spend, finished and verified. Whoever needs to see the product run on an unfamiliar machine, or to satisfy themselves that an interpreter is present and working, gets the line without installing a package, passing an argument or changing a setting — and every later run prints the same text, whatever arguments are passed in and whenever it runs.

| Capability | What it gives you | Hours | Value |
|---|---|---|---|
| Print the welcome line with Python 3 | Anyone with a Python 3 interpreter on hand gets your welcome line, character for character, with nothing to install, configure or supply. Whoever checks a fresh machine or a new interpreter sees the expected result at once, and every later run prints the same text. | 3 | $300 |

# 3. What Is On Your Branch

What you own is production code — the source your product runs to print the welcome line — and it is the whole of what the product is. Anyone who maintains it reads everything the product does in one sitting: there is no dependency to keep compatible, no version to bump, no configuration to get wrong and no interface whose change would ripple elsewhere. A future change, such as wording the line differently, is a single edit in the one place the behaviour lives.

The bill for it is 1 delivered line. Code, comments and removed lines are billed; blank lines are not.

| Category | Files | Code | Comments | Removed | Blank |
|---|---|---|---|---|---|
| Production code | 1 | 1 | 0 | 0 | 0 |

# 4. How It Was Proven

The work reached you already checked, and the effort that checking took sits inside the completed hours rather than ahead of your engineers. Six reviews read the delivered code against the plan it was written to and against the project's own rules, which in this project are the plan's own, since your project declares none beyond them. Three test runs exercised the product the way its user does, starting it and reading the line that came back.

**How the work was checked.**

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "layout": "dagre", "htmlLabels": true, "flowchart": {"theme": "base", "look": "classic", "htmlLabels": true, "padding": 3, "nodeSpacing": 16, "rankSpacing": 22, "diagramPadding": 2, "wrappingWidth": 200}, "themeVariables": {"fontSize": "15px", "primaryColor": "#F4F1FE", "primaryTextColor": "#333333", "primaryBorderColor": "#F4F1FE", "lineColor": "#5B39F3"}, "themeCSS": ".nodeLabel { display: block; box-sizing: border-box; width: 172px; padding: 10px 0 } .nodeLabel b { display: block; font-size: 28px; line-height: 34px; font-weight: 600; color: #5B39F3 }"}}%%
flowchart LR
    tile0["<b>6</b>reviews"] --> tile1["<b>3</b>test runs"] --> tile2["<b>5</b>tests passing"]
```

All five of the checks the plan fixed as its acceptance evidence passed; the project ships no test suite, by the plan's own choice, so those checks are what prove the deliverable. What they establish is the thing your users and your systems depend on: the line arrives spelled exactly as you asked, with capital and lowercase letters as you wrote them, ending where it should, with the run reporting success and nothing else printed alongside it.

That is ground your own engineers would have covered themselves, and the hours this delivery counts include covering it.

# 5. How We Calculated This

Each figure rests on a stated basis, so you can substitute your own hourly rate or team size and reach your own number:

- **The hours: 3.** They are what an engineer working with an AI coding assistant would need for the completed work, with its testing, review and corrections included, and they are the completed hours the Project Guide states.
- **The cost: $300.** Those hours at $100 an hour. It is the engineering cost you avoided, and it stands before the price of Blitzy.
- **The working time: 0.4 working days.** Those hours for one engineer who works 8 hours a day, 40 hours a week and 2,080 hours a year. It counts no weekends; the calendar days in the comparison do.
- **The comparison.** A team divides the work evenly among its engineers, and each of them works 8 hours a day on 5 of every 7 calendar days. Here the work falls to a single engineer, who would be tied up for 0.5 calendar days. Blitzy ties up no engineer while it runs, and this delivery took 0.1 calendar days of run time. The time your team spends approving the plan and reviewing the pull request is not counted in this report.
- **Blitzy's run time: 2 hours.** It counts each clock hour in which the run was working and leaves out the hours it waited. The run works around the clock, so 24 of those hours are one calendar day.
- **The lines: 1.** These are the lines this delivery is billed for at commit `a76f7caf61ab40168593ca8b8089a7156af99601`. The bill also charges the current Project Guide and the current Value Report once each, and those lines are not in this report's figures.
- **The checks: 6 reviews, 3 test runs and 5 tests passing**, as recorded for this delivery.
