# 1. Value Delivered

Your team now owns a task list it can run with nothing but a Python 3 interpreter on the machine: one command starts it, a browser shows it, and any other system in your stack can ask it for a page of tasks and be told how many match in all. Your people no longer read a list from top to bottom to find the tasks that mention a word or the ones due soonest, and no system of yours has to fetch a whole list to count it. Building the same thing — the server, the store of tasks, the searching, sorting and paging behind it, and the view people read it in — would have held one of your engineers for 1.8 working weeks, which is 12.6 calendar days. Those 1.8 working weeks were instead your team's own: your engineers were free for other work while this was built.

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "layout": "dagre", "htmlLabels": true, "flowchart": {"theme": "base", "look": "classic", "htmlLabels": true, "padding": 3, "nodeSpacing": 16, "rankSpacing": 22, "diagramPadding": 2, "wrappingWidth": 200}, "themeVariables": {"fontSize": "15px", "primaryColor": "#F4F1FE", "primaryTextColor": "#333333", "primaryBorderColor": "#F4F1FE", "lineColor": "#5B39F3"}, "themeCSS": ".nodeLabel { display: block; box-sizing: border-box; width: 172px; padding: 10px 0 } .nodeLabel b { display: block; font-size: 28px; line-height: 34px; font-weight: 600; color: #5B39F3 }"}}%%
flowchart LR
    tile0["<b>72</b>engineer-hours"] ~~~ tile1["<b>$7,200</b>cost avoided"] ~~~ tile2["<b>10 hours</b>Blitzy run time"]
```

**Who the work holds, and for how long.** One block is one engineer for one calendar week.

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "gantt": {"displayMode": "compact", "useWidth": 600, "barHeight": 16, "barGap": 0, "topPadding": 28, "leftPadding": 184, "rightPadding": 28, "gridLineStartPadding": 4, "fontSize": 15, "sectionFontSize": 15, "topAxis": true}, "themeVariables": {"taskBkgColor": "#2D1C77", "activeTaskBkgColor": "#5B39F3", "taskTextOutsideColor": "#333333", "taskTextDarkColor": "#333333", "sectionBkgColor": "#FFFFFF", "altSectionBkgColor": "#FFFFFF", "sectionBkgColor2": "#FFFFFF", "titleColor": "#333333", "textColor": "#666666"}, "themeCSS": ".task { stroke: #FFFFFF; stroke-width: 2px; rx: 3px } .active0 { stroke-width: 0 } .taskText, .taskTextOutsideRight, .taskTextOutsideLeft, .grid .tick, .grid ~ .grid .domain { display: none } .grid .domain { display: block; stroke: #FFFFFF; stroke-width: 3000px } .grid ~ .grid .tick { display: block } .grid .tick line { stroke: #E4DEFD } .grid .tick text { font-size: 12px; transform: translateY(-5px) } .activeText0 { display: block } .activeText0:not(.taskTextOutsideRight) { fill: #FFFFFF !important } .sectionTitle0 { transform: translateX(-10px) } .task1 { transform: translateY(8px) } .task2 { transform: translateY(16px) } .task3 { transform: translateY(24px) } .sectionTitle1 { transform: translate(-10px, 8px) } .sectionTitle2 { transform: translate(-10px, 16px) } .sectionTitle3 { transform: translate(-10px, 24px) }"}}%%
gantt
    dateFormat YYYY-MM-DD
    axisFormat Week %-W
    tickInterval 1week
    weekday monday
    todayMarker off
    section Blitzy, 0.4 days
    none of your engineers :active, 2001-01-01, 9.5h
    section 1 engineer, 12.6 days
    held :2001-01-01, 168h; held :2001-01-08, 134.3h
```

That freedom is what matters to a team with other work already waiting. An engineer working with an AI coding assistant stays attached to the work for all of its hours, starting each piece, steering it and checking what comes back, so a job of this size would have sat on one person's calendar for the whole 1.8 working weeks. With Blitzy your team approves the plan beforehand and reviews the branch afterwards, and is free in between — 1.8 working weeks your roadmap did not have to give up, and a reviewed, checked task list where there was nothing to run before.

# 2. What You Can Do Now

Your team can run a task list it owns outright, and the list answers both the people who read it and the systems that call it. Nothing has to be installed, configured, connected or deployed for any of it: a Python 3 interpreter and the command that starts the list are the whole of it, and the tasks that come with it are yours to replace with your own.

**Completed hours by capability.**

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "xyChart": {"width": 600, "height": 190, "showDataLabel": true, "showDataLabelOutsideBar": true, "plotReservedSpacePercent": 45, "xAxis": {"labelFontSize": 15, "labelPadding": 8, "showTick": false, "axisLineWidth": 1}, "yAxis": {"showLabel": false, "showTick": false, "showTitle": false, "showAxisLine": false}}, "themeVariables": {"xyChart": {"backgroundColor": "#FFFFFF", "plotColorPalette": "#5B39F3", "xAxisLabelColor": "#333333", "xAxisLineColor": "#C9C2E8", "dataLabelColor": "#333333"}}, "themeCSS": ".left-axis text { font-size-adjust: 0.52 } .bar-plot-0 text { font-size: 15px; font-weight: 600 } .bar-plot-0 rect { rx: 2px }"}}%%
xychart-beta horizontal
    x-axis ["Run the task list from a single command", "See clearly when nothing matches", "Order the list the way you need", "Find a task as you type", "Check a Python setup in one command"]
    y-axis 0 --> 58
    bar [48, 8, 7, 6, 3]
```

| Capability | What it gives you | Hours | Value |
|---|---|---|---|
| Run the task list from a single command | Your team starts the task list with one command and reads it in a browser, with no installer, configuration file, database or companion service to maintain. A system that asks for a slice of the tasks receives that slice together with the true number of matching tasks, so it never has to download the whole list to count it. | 48 | $4,800 |
| See clearly when nothing matches | Someone whose search finds nothing, or who opens a list that has nothing in it yet, is told so in a plain sentence beside a picture of the empty case, rather than left looking at a blank space and wondering whether the page broke. | 8 | $800 |
| Order the list the way you need | A reader picks how the list is ordered — when a task was created, when it is due, its priority or its status, each in either direction — and the whole list reorders at once. Tasks with no due date sink to the bottom, and tasks that tie always appear in the same order, so what a reader sees can be relied on. | 7 | $700 |
| Find a task as you type | A reader types part of a title or a description and the list narrows to the matches, whichever case they typed it in, searching the whole set of tasks rather than the page on screen. The list waits for a pause in typing before asking again, so a fast typist is not answered by a flickering list. | 6 | $600 |
| Check a Python setup in one command | A developer confirming that a machine is ready for Python work runs one command, reads the welcome line it prints and sees a clean exit — the same line every time, with nothing else written alongside it. | 3 | $300 |

# 3. What Is On Your Branch

Everything you are billed for is the product your team will run: 1,814 billed lines, all of it production code. Every billed line earns its place in the repository, so a maintainer carries no scaffolding and no paperwork alongside the product. Code, comments and removed lines are billed, and blank lines are not.

| Category | Files | Code | Comments | Removed | Blank |
|---|---|---|---|---|---|
| Production code | 14 | 1,606 | 208 | 0 | 193 |

What that production code gives whoever maintains it is an application that runs where it lies. It asks for a Python 3 interpreter and nothing else: no dependency to install, no manifest to keep current, no build step and no compiled output, so a change is an edit to a readable file followed by the same one command. The task data is plain JSON, which means whoever owns the list can change it in a text editor without going near the code. The browser side is plain HTML, CSS and JavaScript that any web developer on your team can read, and the screen is assembled from small parts that stand apart from one another, so altering one leaves the rest alone. Everything the delivery does is visible in source, with no generated or bundled code in between for a maintainer to unpick.

# 4. How It Was Proven

You can rely on what reached you, because it arrived already checked. The 72 completed hours are not hours of writing code alone: they include the testing, the review and the corrections your own engineers would have carried out had they built this, so all of that effort is part of what your team was spared.

**How the work was checked.**

```mermaid
%%{init: {"theme": "base", "fontFamily": "Inter, Segoe UI, Helvetica, Arial, sans-serif", "layout": "dagre", "htmlLabels": true, "flowchart": {"theme": "base", "look": "classic", "htmlLabels": true, "padding": 3, "nodeSpacing": 16, "rankSpacing": 22, "diagramPadding": 2, "wrappingWidth": 200}, "themeVariables": {"fontSize": "15px", "primaryColor": "#F4F1FE", "primaryTextColor": "#333333", "primaryBorderColor": "#F4F1FE", "lineColor": "#5B39F3"}, "themeCSS": ".nodeLabel { display: block; box-sizing: border-box; width: 120px; padding: 10px 0 } .nodeLabel b { display: block; font-size: 28px; line-height: 34px; font-weight: 600; color: #5B39F3 }"}}%%
flowchart LR
    tile0["<b>12</b>reviews"] --> tile1["<b>9</b>test runs"] --> tile2["<b>31</b>issues found"] --> tile3["<b>104</b>tests passing"]
```

The delivered code was read against the plan and the requirements 12 times, and 9 test runs exercised the running product the way its users and the other systems that call it do — starting the server, asking it for pages, searching, sorting and opening the view in a browser. The 31 issues those checks turned up were each corrected before the work reached you, and the 104 acceptance checks behind the delivery all pass.

What the checks leave you able to say is concrete. The welcome line prints exactly the text that was requested and nothing else, and exits cleanly. A request for a page of tasks is answered with the true number of matching tasks behind it, whether the page is full, empty or the last one. A request for a page number, page size, sort or direction that makes no sense is refused with a plain message rather than a wrong count or a broken screen; anything other than a read is refused; addresses outside the files the list serves are turned away; and a corrupted task file stops the server with one clear line rather than a spill of errors. Searching finds a word in a title or a description whatever case it was typed in, and finds it across the whole list rather than only the page on screen. Each of the eight orderings placed the tasks where an independent calculation expected them. A burst of typing asks the server once rather than once per letter. The view holds its layout at the window widths it was checked at, says so plainly when there is nothing to show, and is served so that a browser neither guesses at what it is handed nor lets another site frame it.

# 5. How We Calculated This

Each figure in this report rests on the following, so you can put in your own rate or your own team and reach your own number.

- **The hours.** The 72 hours are what an engineer working with an AI coding assistant would need for the completed work, with its testing, review and corrections included. They are the completed hours the Project Guide states.
- **The cost.** The 72 hours at $100 an hour come to $7,200. That is the engineering cost avoided, before the price of Blitzy.
- **The working time.** The 72 hours for one engineer who works 8 hours a day, 40 hours a week and 2,080 hours a year come to 1.8 working weeks. Working time counts no weekends; calendar days do.
- **The comparison.** A team divides the work evenly among its engineers, and each of them works 8 hours a day on 5 of every 7 calendar days. One engineer alone would therefore be tied up for 12.6 calendar days, which is the same 1.8 working weeks read on a calendar.
- **Blitzy's share of your engineers.** Blitzy ties up no engineer while the run works. The time your team spends approving the plan before it and reviewing the branch after it is not counted in this report.
- **Blitzy's run time.** The 10 hours of run time count each clock hour in which the run was working and leave out the hours it waited. It works around the clock, so 24 of those hours are one calendar day and 10 hours come to 0.4 calendar days.
- **The lines.** The 1,814 lines are the ones this delivery is billed for, at commit 41196d143a8d0e1cd13c060058fd4ea3dfd50544. The bill also charges the current Project Guide and the current Value Report once each, and those lines are not among these figures. Measuring the delivered files by category counts code, comments and removed lines as billed and leaves out blank lines, which gives 1,606 lines of code, 208 of comments and no removed lines.
- **The capability values.** Each value in "2. What You Can Do Now" is that capability's hours at $100 an hour, and each capability's hours are the completed hours the Project Guide states for it.
