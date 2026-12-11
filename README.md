<!--
  README TEMPLATE — xem HUONG_DAN.md để biết cách dùng.
  1. Tạo banner:   python tools/make_banner.py --code ... --title ... --tagline ... --chips ... --accent ... --motif ...
  2. Thay mọi {{PLACEHOLDER}} bên dưới; xoá khối nào không dùng (nhớ xoá cả link tương ứng ở hàng nav).
  3. Kiểm tra:     python tools/check_readme.py
  Comment này có thể xoá sau khi điền xong.
-->
<p align="center">
  <img src="assets/banner.svg" width="100%" alt="{{PROJECT_NAME}} — {{TAGLINE}}" />
</p>

<p align="center">
  <a href="#overview">Overview</a> &nbsp;·&nbsp;
  <a href="#highlights">Highlights</a> &nbsp;·&nbsp;
  <a href="#architecture">Architecture</a> &nbsp;·&nbsp;
  <a href="#getting-started">Getting started</a> &nbsp;·&nbsp;
  <a href="#documentation">Docs</a> &nbsp;·&nbsp;
  <a href="#team">Team</a>
</p>

<br />

## Overview

{{OVERVIEW — 2–3 sentences: what it is, who uses it, what problem it removes. Bold the 2–3 key technologies.}}

| Course | Lecturer | Team | Timeline | Status |
| :-- | :-- | :-- | :-- | :-- |
| {{COURSE_CODE}} · {{COURSE_NAME — English name (Tên tiếng Việt)}} · UIT, VNU-HCM | {{LECTURER — English title + full name, e.g. Dr. Nguyễn Văn A / M.Sc. Trần Thị B}} | {{TEAM_SIZE}} members | {{TIMELINE}} | {{STATUS}} |

## Highlights

<!-- 6 cards: short bold title + one sentence. Name real classes/screens in <code> so readers can find them. -->
<table>
  <tr>
    <td width="33%" valign="top">
      <b>{{FEATURE_1}}</b><br />
      <sub>{{FEATURE_1_DESC}}</sub>
    </td>
    <td width="33%" valign="top">
      <b>{{FEATURE_2}}</b><br />
      <sub>{{FEATURE_2_DESC}}</sub>
    </td>
    <td width="33%" valign="top">
      <b>{{FEATURE_3}}</b><br />
      <sub>{{FEATURE_3_DESC}}</sub>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <b>{{FEATURE_4}}</b><br />
      <sub>{{FEATURE_4_DESC}}</sub>
    </td>
    <td valign="top">
      <b>{{FEATURE_5}}</b><br />
      <sub>{{FEATURE_5_DESC}}</sub>
    </td>
    <td valign="top">
      <b>{{FEATURE_6}}</b><br />
      <sub>{{FEATURE_6_DESC}}</sub>
    </td>
  </tr>
</table>

## Architecture

<!-- Keep the diagram small: 4–8 boxes, few crossing arrows. Group many similar boxes in a subgraph. -->
```mermaid
flowchart LR
    UI["{{CLIENT}}"] --> SV["{{BACKEND_OR_LAYER}}"]
    SV --> DB[("{{DATABASE}}")]
```

{{ARCHITECTURE — 2–3 sentences: the style (layered, client–server, MVVM, microservices…), how data flows, where the main code lives.}}

<details open>
<summary><b>Tech stack</b></summary>
<br />

| Layer | Technology |
| :-- | :-- |
| {{LAYER}} | {{TECHNOLOGIES}} |

</details>

<details open>
<summary><b>Project structure</b></summary>
<br />

```text
{{REPO}}/
├── {{FOLDER}}/        {{PURPOSE}}
└── {{FILE}}           {{PURPOSE}}
```

</details>

## Getting started

You need {{PREREQUISITES — bold each tool, e.g. **.NET 9 SDK**, **SQL Server**}}.

**1 · Clone**

```bash
git clone https://github.com/{{GITHUB_OWNER}}/{{REPO}}.git
cd {{REPO}}
```

**2 · Configure** — {{CONFIG — exact file path and key to set. Never paste real passwords or keys: point to .env / user-secrets instead.}}

**3 · Run**

```bash
{{RUN_COMMAND}}
```

### Tests

{{TESTS — command to run them, or where manual test cases live. Say honestly if there are none.}}

## Documentation

- **[{{DOC_TITLE}}]({{DOC_PATH}})** — {{DOC_DESCRIPTION}}

## Team

<!-- One <td> per member. Avatar comes from github.com/<user>.png -->
<table>
  <tr>
    <td align="center" width="120"><a href="https://github.com/{{GITHUB_USER}}"><img src="https://github.com/{{GITHUB_USER}}.png" width="72" alt="" /><br /><sub><b>{{MEMBER_NAME}}</b></sub></a></td>
  </tr>
</table>

<sub>Built for {{COURSE_CODE}} at the University of Information Technology, VNU-HCM. Academic project — no open-source license is granted; all rights reserved by the authors.</sub>
