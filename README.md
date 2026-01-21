# AI-First CRM – HCP Interaction Module

## Problem Statement
This project demonstrates an AI-first CRM module designed for Life Sciences field representatives.
The goal is to log Healthcare Professional (HCP) interactions using either a structured form or a conversational AI interface.

## Core Feature
Log Interaction Screen:
- Manual form-based interaction logging
- AI-powered chat-based interaction logging
- Automatic summarization and entity extraction using LLMs

## Architecture Overview
Frontend (React + Redux)
→ Backend (FastAPI)
→ LangGraph AI Agent
→ LLM (Groq – gemma2-9b-it)
→ SQL Database (PostgreSQL / MySQL)

## Role of LangGraph Agent
The LangGraph agent acts as an intelligent orchestrator that:
- Understands user intent from chat messages
- Decides which tool to invoke
- Extracts structured CRM data using LLMs
- Persists interaction data into the database

## LangGraph Tools
1. Log Interaction Tool – Extracts and saves interaction data from chat/form
2. Edit Interaction Tool – Allows updating previously logged interactions
3. Fetch HCP History Tool – Retrieves past interactions for a doctor
4. Sentiment Analysis Tool – Identifies HCP sentiment
5. Follow-up Recommendation Tool – Suggests next actions

## Tech Stack
Frontend: React, Redux, Google Inter Font  
Backend: Python, FastAPI  
AI Framework: LangGraph  
LLM: Groq (gemma2-9b-it)  
Database: PostgreSQL / MySQL
