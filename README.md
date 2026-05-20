# Pediatric Neurology Mental Health Screener

An AI-powered screening prototype for identifying anxiety and depression signals from pediatric neurology clinical notes.

## Overview

This project uses the OpenAI API to analyze pediatric neurology clinical narratives — particularly from epilepsy and migraine clinics — and extract structured mental health signals including:

- anxiety detection
- depression detection
- severity estimation
- existing mental health care status

The system can also identify patients with unmet mental health needs for potential referral and follow-up.

## Features

- End-to-end LLM screening pipeline
- Synthetic clinical note generation
- Structured JSON outputs
- Referral candidate filtering
- Streamlit demo UI
- Basic evaluation pipeline

## Current Limitations

- Current prototype uses OpenAI API and is not suitable for PHI-sensitive clinical deployment
- Synthetic data only
- Future work includes local Gemma model deployment using Ollama and containerized workflows

## Setup

Install dependencies:

```bash
pip install -r requirements.txt

OPENAI_API_KEY=your_key_here

streamlit run app.py