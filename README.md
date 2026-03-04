# RobotSpareBin Industries - Order Automation Robot

This is an automated robot built with **Robocorp** (Python) as part of the "Level 2" automation training. The robot automates the process of ordering custom robots from RobotSpareBin Industries based on a data file.

## 🤖 Robot Capabilities

- **Automated Data Retrieval**: The robot autonomously downloads the latest `orders.csv` file directly from the source.
- **Resilient Ordering**: Built-in error handling to manage server-side glitches on the ordering website (retries submission until successful).
- **Document Generation**: 
    - Generates a HTML-based receipt for every order.
    - Saves receipts as PDF files.
    - Captures a screenshot of each ordered robot.
    - **Embeds** the robot screenshot directly into the corresponding receipt PDF.
- **Archiving**: Consolidates all generated PDF receipts into a single `all_receipts.zip` archive located in the output directory.

## 🛠️ Requirements & Tech Stack

- **Language**: Python
- **Framework**: [Robocorp](https://robocorp.com/) / [RPA Framework](https://rpaframework.org/)
- **Libraries**: `robocorp-browser`, `robocorp-tasks`, `RPA.PDF`, `RPA.Archive`, `RPA.HTTP`

## 🚀 How to Run

This robot is designed to be **zero-config**. You don't need to manually install dependencies or move files.

### Option 1: VS Code (Recommended)
1. Install the [Robocorp Code extension](https://marketplace.visualstudio.com/items?itemName=robocorp.robocorp-code) in VS Code.
2. Clone this repository.
3. Open the command palette (`Ctrl+Shift+P`) and select **Robocorp: Run Robot**.

### Option 2: Command Line (RCC)
If you have the Robocorp CLI (`rcc`) installed:
```bash
rcc run