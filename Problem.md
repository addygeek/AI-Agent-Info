Cyfuture India Pvt. Ltd.
Engineering Campus 2026 – GenAI & Agentic AI Assignment
Candidate: Aditya Kumar
Question 1
AI Agent for Structured and Adaptive Learning Planning
1. System Architecture Overview
High-Level Agent Flow
User (Goal + Preferences + Constraints)
            ↓
Multi-Modal Input Interface (Chat / Voice / API)
            ↓
User Context & Intent Analyzer
            ↓
Agent Orchestrator (LLM Core)
            ↓
Task Decomposition & Planning Engine
            ↓
Feasibility Evaluator
            ↓
Adaptive Schedule Generator
            ↓
Learning Resource Retrieval System (RAG)
            ↓
Plan Assembly & Personalization
            ↓
User Plan Output
            ↓
User Feedback Loop
            ↓
Progress Tracker & Memory Store
            ↓
Plan Revision Engine
            ↓
Updated Learning Plan

2. Detailed Internal Agent Architecture
Component-Level Flow
1. User Interface Layer
   - Chat UI / Voice Input / API

2. Input Understanding Layer
   - Intent Detection
   - Goal Extraction
   - Constraint Parsing
   - User Profile Retrieval

3. Agent Orchestrator (Core Brain)
   - LLM-based decision engine
   - Tracks state of learning session
   - Decides next action

4. Task Decomposition Engine
   - Breaks goal into:
     • Modules
     • Subtopics
     • Milestones
   - Uses curriculum knowledge base

5. Knowledge Retrieval System (RAG)
   - Vector database of curated learning resources
   - Retrieves:
     • Topic structures
     • Recommended materials
     • Difficulty levels

6. Effort Estimation Module
   - Estimates:
     • Time per topic
     • Cognitive load
     • Prerequisite gaps

7. Schedule Planner
   - Builds day-wise schedule
   - Considers:
     • Available time per day
     • Preferred learning style
     • Deadlines

8. Feasibility Evaluator
   - Checks:
     • Overloaded days
     • Unrealistic timelines
     • Missing prerequisites
   - Sends plan back for revision if needed

9. Plan Assembler
   - Combines:
     • Schedule
     • Learning resources
     • Milestones

10. User Feedback Processor
   - Accepts:
     • Progress updates
     • Difficulty feedback
     • Time constraint changes

11. Progress & Memory Store
   - Stores:
     • Completed modules
     • User preferences
     • Past schedules
     • Performance metrics

12. Plan Revision Engine
   - Recalculates:
     • Remaining topics
     • New schedule
     • Adjusted milestones

13. Response Generator
   - Produces final plan
   - Sends to user

3. Core Agent Reasoning Loop
The system follows a continuous adaptive planning cycle:
Sense → Plan → Evaluate → Act → Observe → Revise → Respond

Step-by-step logic:
Understand learning goal.
Decompose into modules.
Estimate effort per module.
Build schedule.
Evaluate feasibility.
Deliver plan.
Accept feedback.
Update memory.
Revise remaining plan.
This loop continues until the goal is completed.

4. Example Agent Execution
User Input
“I want to learn Data Science in 30 days. I can study 3 hours per day.”
Agent Plan
Step 1 – Decomposition
Python basics
Statistics fundamentals
Data analysis
Machine learning
Mini project
Step 2 – Effort Estimation
Python: 15 hours
Statistics: 20 hours
ML basics: 30 hours
Project: 15 hours
Step 3 – Schedule Generation
3 hours/day × 30 days = 90 hours
Adjust plan to fit time
Step 4 – Feasibility Check
Detect overload in ML phase
Redistribute time
Step 5 – Output Plan
Day-wise schedule
Resources per topic
Milestones every week

After Feedback
User says:
“I’m struggling with statistics and missed two days.”
Agent:
Updates memory.
Shifts ML modules forward.
Extends statistics block.
Rebuilds remaining schedule.

5. Libraries and Frameworks (with Justification)
Core Agent Framework
LangGraph / LangChain
Used for agent orchestration.
Supports multi-step reasoning.
Enables tool-based execution.
Good for stateful workflows.
Why:
Industry-standard framework for building multi-step AI agents.

LLM Layer
OpenAI GPT / Llama / Mistral
For reasoning and planning.
Handles decomposition and feedback interpretation.
Why:
Strong reasoning capabilities required for adaptive planning.

Knowledge Retrieval (RAG)
Vector Database:
FAISS / Chroma / Weaviate
Embedding Models:
OpenAI embeddings
SentenceTransformers
Why:
Efficient semantic search over curated learning materials.

Memory & User Context
Database:
PostgreSQL or MongoDB
Stores:
User history
Completed modules
Preferences
Performance metrics
Why:
Persistent long-term memory across sessions.

Scheduling & Optimization
Python Libraries:
NumPy / Pandas (time calculations)
OR-Tools (optional constraint optimization)
Why:
Efficient effort estimation and schedule optimization.
Backend & APIs
Framework: FastAPI
Why:Lightweight, fast, and suitable for AI microservices.
Frontend (Optional)
React or Next.js For chat-based learning interface.

6. Short Written Explanation 
The system is designed around a central AI agent that acts as an intelligent learning planner. The agent receives the user’s learning goal, constraints, and preferences through a multi-modal interface. An LLM-based orchestrator interprets the goal and uses a task decomposition engine to break it into structured learning units and milestones. A knowledge retrieval module provides curated topic structures and reference materials using a vector database. An effort estimation module calculates the time required for each unit, and a scheduling engine generates a day-wise learning plan based on user constraints. A feasibility evaluator ensures that the schedule is realistic and adjusts it if needed.
During execution, the agent stores user progress and preferences in a persistent memory system. When the user provides feedback, such as missed days or difficulty with topics, a plan revision engine recalculates the remaining schedule and milestones. The agent continuously follows a planning–evaluation–revision loop, enabling adaptive and personalized learning paths. This architecture supports multi-step reasoning, dynamic tool usage, and long-term user context, making it suitable for real-world adaptive learning systems.
7. Diagram
Draw a block diagram with these main boxes:
User
↓
Input Interface
↓
Agent Orchestrator
↓
Task Decomposition
↓
Effort Estimation
↓
Schedule Planner
↓
Feasibility Evaluator
↓
Resource Retrieval (RAG)
↓
Plan Assembler
↓
User Output
↓
Feedback
↓
Memory + Progress Tracker
↓
Plan Revision Engine
↓
Back to Agent


