# Overview

This is a Hybrid Word Game that combines three classic word games - Wordle, Hangman, and Crossword - into a single progressive gaming experience. Players select a theme and must complete all three stages using words from that theme. The game features a modular architecture with separate classes for each game stage, shared word data organized by themes, and a main game controller that manages progression through the stages.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Game Structure
The application follows a modular, stage-based architecture where each word game is implemented as a separate class:

- **WordleStage**: Implements the Wordle game mechanics with color-coded feedback (green for correct position, yellow for wrong position, gray for not in word)
- **HangmanStage**: Handles traditional hangman gameplay with ASCII art progression and guess tracking
- **CrosswordStage**: Creates crossword puzzles by finding common letters between two words and generating intersecting grids
- **HybridWordGame**: Main controller class that manages game flow, theme selection, and stage progression

## Data Management
The word data is centralized in a theme-based dictionary structure:
- Words are categorized by themes (Animals, Programming, Geography)
- Each theme contains separate word lists for different game types (wordle_words for 5-letter words, hangman_words for longer words)
- This ensures thematic consistency across all three game stages

## Game Flow Design
The game follows a linear progression model:
1. Theme selection at startup
2. Sequential completion of Wordle → Hangman → Crossword stages
3. Progress tracking with visual indicators
4. Stage completion validation before advancing

## User Interface
The application uses a console-based interface with:
- Screen clearing functionality for clean transitions
- Color-coded feedback using ANSI escape codes
- ASCII art for hangman visualization
- Grid-based display for crossword puzzles

## Word Selection Logic
Smart word selection ensures game compatibility:
- Wordle words are randomly selected from theme-appropriate 5-letter words
- Hangman words are chosen to be compatible with the Wordle word (likely sharing letters for crossword stage)
- Crossword stage uses both previous words to create intersecting puzzles

# External Dependencies

## Standard Library
- **random**: Used for word selection from theme dictionaries
- **os**: Provides cross-platform screen clearing functionality

## No External Packages
The application is designed to run with only Python standard library dependencies, making it lightweight and easily deployable without package management concerns.