# Office Event Planner AI

## Overview

Office Event Planner AI helps HR teams, managers, and event organizers create office treasure hunts and engagement activities in minutes using AI.

## Problem

Creating workplace engagement activities requires significant planning effort.

Organizers spend hours creating:

* Team assignments
* Clues
* Storylines
* Routes
* Event instructions

This often limits how frequently organizations can run team-building activities.

## Solution

Office Event Planner AI uses Microsoft Foundry GPT-4.1-mini to automatically generate:

* Team routes
* Treasure hunt storylines
* AI-generated clues
* Event plans
* Team-based activities

## Technology Stack

* Python
* Streamlit
* Microsoft Foundry
* Azure OpenAI GPT-4.1-mini
* GitHub Copilot

## Features

- AI-generated event storylines
- AI-generated treasure hunt clues
- Dynamic team creation
- Unique team routes
- Shared or individual treasure modes
- Theme-based event generation
- Azure OpenAI GPT-4.1-mini integration

## How It Works

1. Enter participant count
2. Enter team size
3. Enter office locations
4. Select event theme
5. Generate event

The system automatically creates:

- Teams
- Routes
- Storyline
- Treasure hunt clues
- Treasure locations

## Screenshots

![Homepage](screenshots/01_homepage.png)

![Event Summary](screenshots/02_event_summary.png)

![Storyline](screenshots/03_storyline_generation.png)

![Clues](screenshots/04_team_route_and_clues.png)

![Final Output](screenshots/05_final_output.png)

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py


## Future Enhancements

* QR-code based clues
* Mobile event experience
* Automated scoring
* Leaderboards
* Foundry IQ integration for organization-aware clue generation

## Microsoft Foundry Integration

The application uses Microsoft Foundry GPT-4.1-mini to generate event storylines and clues.

Future versions will integrate Foundry IQ to retrieve organization-specific knowledge such as office layouts, onboarding documents, and workplace resources to generate grounded and context-aware treasure hunts.

## GitHub Copilot Usage

GitHub Copilot was used during development to accelerate coding, debugging, and application design.
