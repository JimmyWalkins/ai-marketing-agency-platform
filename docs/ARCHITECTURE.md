# Architecture & Implementation Plan

## 1. Lead Intake
- Endpoint: POST /webhooks/leads
- Payload: {name, email, phone, business, location, source, ...}
- Store in CRM, trigger outreach sequence.

## 2. Auto Cold Contact / Responder
### Email Sequence
- Day 0: Personalized intro + preview teaser
- Day 2: Follow-up with asset preview link
- Day 5: Case study / social proof
- AI Responder: On reply, classify intent, book call or answer questions.

### SMS Sequence
- Instant or Day 1: Short SMS with link to preview
- Follow-ups if no reply
- Two-way: AI agent responds to inbound SMS

**Integration**: Twilio for SMS, Resend for Email. Use webhooks for inbound.

## 3. AI Asset Preview Agent
For each lead:
- Generate website mockup (prompt LLM + image gen)
- Ad creative previews (Google/Facebook styles)
- Local SEO opportunity report
- Send as PDF/link or email gallery

**Prompt Example**:
"You are a marketing AI. For business {name} in {location} offering {services}, create a high-converting website homepage preview description and ad copy."

## 4. Paid Customer Autopilot
On payment confirmation (Stripe webhook):
1. **Website**:
   - AI generates full site content from business data
   - Use Next.js template with dynamic pages
   - Deploy to Vercel via API
2. **Google Ads**:
   - Create campaign, ad groups, keywords, responsive search ads
   - Set budget, targeting (local)
3. **Facebook/Meta Ads**:
   - Create campaign, ad set, creatives
4. **Local SEO**:
   - Optimize Google Business Profile (posts, photos, Q&A, services)
   - Generate and schedule content
   - Citation building (manual or tool integration)
   - Review request automation

## AI Agents
- **Outreach Agent**: Personalizes messages, handles conversations.
- **Preview Agent**: Generates visuals and reports.
- **Delivery Agent**: Executes website/ads/SEO tasks with human approval gates where needed.

## Database Schema (Simplified)
- leads (id, name, email, phone, status, business_data jsonb)
- sequences (lead_id, channel, step, sent_at)
- clients (lead_id, paid, website_url, ads_accounts)
- tasks (client_id, type, status, result)

## Next Steps
1. Implement core backend.
2. Add API keys for Twilio, Resend, Vercel, Google, Meta.
3. Build approval dashboards for high-risk actions (ad spend).
4. Test with sample leads.
