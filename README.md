<!-- Animated Typing Header -->
<div align="center">
  <a href="https://github.com/shrivashadi/You-Tube-Trend">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=28&pause=1000&color=FF0000&center=true&vCenter=true&width=700&lines=YouTube+Trending+Data+Pipeline;Automated+ETL+%7C+Docker+%7C+CI%2FCD;Built+with+Python+%26+Telegram+Bot" alt="Typing SVG" />
  </a>

  <p align="center">
    An end-to-end automated data engineering pipeline that fetches live YouTube trending videos, cleans & transforms the data, stores daily history, and notifies via Telegram Bot.
  </p>

  <!-- Animated & Dynamic Badges -->
  <p align="center">
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
    <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
    <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
    <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=github-actions&logoColor=white" />
    <img src="https://img.shields.io/badge/YouTube_API-FF0000?style=for-the-badge&logo=youtube&logoColor=white" />
    <img src="https://img.shields.io/badge/Telegram_Bot-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" />
  </p>

  <img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="700" alt="Animated Divider" />
</div>

---

## Architecture Workflow

```mermaid
flowchart LR
    A[YouTube Data API v3] -->|fetch.py| B(Raw JSON Data)
    B -->|clean.py| C(Cleaned CSV)
    C -->|load.py| D[(Database / Daily History)]
    D -->|bot.py| E[Telegram Bot Alerts]
    F[Docker Compose & Cron] -.->|Automates| A
    G[GitHub Actions CI/CD] -.->|Validates & Deploys| F
