# AI Marketing Agency Platform

Automated marketing agency system that integrates with your lead generator, handles cold outreach via SMS and email with AI responders, generates asset previews for prospects, and on conversion automates website builds/deployments, Google/Facebook Ads, and local SEO optimization on autopilot.

## Architecture Overview

```
Lead Generator → Webhook/API → Lead CRM
                ↓
Auto Cold Outreach (Email + SMS + AI Responder)
                ↓
AI Asset Preview Agent (Website mocks, Ad creatives, SEO reports)
                ↓
Conversion → Paid Client Onboarding
                ↓
Autopilot: Website Builder → Deploy (Vercel)
           Google Ads Campaign Creator
           Meta/Facebook Ads
           Local SEO (GBP optimization, citations, content)
```

## Key Components

1. **Lead Integration**: Accepts leads from your generator via webhook.
2. **Outreach Engine**: Sequences with Twilio (SMS) + SendGrid/Resend (Email). AI agent handles replies.
3. **Preview Agent**: Uses LLMs + image gen for personalized asset previews sent to leads.
4. **Paid Autopilot**:
   - Website: Template + AI content → Next.js → Vercel deploy
   - Ads: Google Ads API + Meta Marketing API
   - SEO: Google Business Profile API + content gen + citation tools

## Tech Stack

- Backend: Python FastAPI or Node.js
- Database: PostgreSQL / Supabase
- AI: xAI Grok / OpenAI for agents
- SMS: Twilio
- Email: Resend / SendGrid
- Deploy: Vercel
- Ads: Official APIs
- SEO: GBP API (requires approval)

## Legal Notes (Critical)

- Cold SMS requires prior express written consent (TCPA). Use for warm leads or with opt-in.
- Email must comply with CAN-SPAM / GDPR.
- Always include opt-out.

## Setup

See docs/ for detailed guides and agent prompts.

Repo: https://github.com/JimmyWalkins/ai-marketing-agency-platform
