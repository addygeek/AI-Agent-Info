# System Architecture

## 1. Overview

The Adaptive AI Learning Planner is an agent-driven system designed to help users achieve structured learning goals. The system is centered around an intelligent AI agent that performs multi-step reasoning, tool selection, and plan revision to create a dynamic and realistic learning roadmap.

## 2. Core Agent Flow

The data flow through the system is as follows:

1.  **User Input**: User provides goal, timeline, constraints, and preferences via the Input Interface.
2.  **Input Interface**: Captures the input (Chat, Voice, or API).
3.  **Intent & Context Analyzer**: Parses the user's intent and extracts relevant context.
4.  **Agent Orchestrator (LLM Core)**: The central brain that controls task flow and selects tools.
5.  **Task Decomposition Engine**: Breaks the high-level goal into manageable modules, subtopics, and milestones.
6.  **Effort Estimation Module**: Estimates time per topic and detects prerequisite gaps.
7.  **Schedule Planner**: Generates a day-wise study plan considering daily availability and deadlines.
8.  **Feasibility Evaluator**: Validates the schedule for realism and suggests adjustments if overloaded.
9.  **Knowledge Retrieval (RAG)**: Retrieves topic structures and curated learning resources from the Vector DB.
10. **Plan Assembler**: Combines the schedule, resources, and milestones into a cohesive plan.
11. **User Output**: Delivers the structured learning plan to the user.
12. **Feedback Loop**: Accepts user feedback (e.g., missed days, difficulty reports).
13. **Memory & Progress Tracker**: Stores progress, preferences, and performance history.
14. **Plan Revision Engine**: Recalculates and adjusts the plan based on feedback and progress.
15. **Updated Plan**: Delivers the revised plan to the user.

## 3. Internal Components

### 3.1. Input Interface
-   **Chat interface**: Text-based interaction.
-   **Voice interface**: Speech-to-text input.
-   **API endpoint**: Programmatic access.

### 3.2. Agent Orchestrator
-   **Function**: LLM-based reasoning engine.
-   **Responsibilities**: Controls task flow, selects appropriate tools, and manages the session state.

### 3.3. Task Decomposition Engine
-   **Function**: Breaks goals into smaller units.
-   **Key Outputs**: Modules, Subtopics, Milestones.

### 3.4. Knowledge Retrieval System (RAG)
-   **Storage**: Vector database (FAISS/Chroma).
-   **Content**: Curated course structures, technical documentation, educational content.
-   **Function**: Uses semantic search to find relevant materials.

### 3.5. Effort Estimation Module
-   **Function**: Predicts time required for each topic.
-   **Analysis**: Complexity analysis and prerequisite checking.

### 3.6. Schedule Planner
-   **Function**: Creates day-wise schedules.
-   **Constraints**: Available hours, deadlines, topic difficulty.

### 3.7. Feasibility Evaluator
-   **Function**: Validates schedule realism.
-   **Checks**: Detects overloaded days and unachievable deadlines.

### 3.8. Memory Store
-   **Storage**: Database (PostgreSQL/MongoDB).
-   **Data**: User progress, preferences, past schedules, completed modules.

### 3.9. Plan Revision Engine
-   **Function**: Adapts the plan dynamically.
-   **Triggers**: User feedback, missed deadlines, performance metrics.

### 3.10. Response Generator
-   **Function**: Formats the final output.
-   **Outputs**: Structured learning plans, progress reports.

## 4. Agent Decision Logic

The agent operates on a continuous reasoning loop:

1.  **Understand** goal.
2.  **Decompose** into units.
3.  **Estimate** effort.
4.  **Generate** schedule.
5.  **Evaluate** feasibility.
6.  **Deliver** plan.
7.  **Accept** feedback.
8.  **Update** memory.
9.  **Revise** plan.
10. **Repeat** until goal complete.

## 5. Technology Stack

-   **Agent Framework**: LangGraph / LangChain (for orchestration and reasoning).
-   **LLM**: OpenAI GPT / Llama / Mistral (for planning and reasoning).
-   **Knowledge Retrieval**: FAISS / Chroma (Vector DB), SentenceTransformers (Embeddings).
-   **Memory Storage**: PostgreSQL or MongoDB.
-   **Backend**: FastAPI.
-   **Optimization**: NumPy / Pandas.
