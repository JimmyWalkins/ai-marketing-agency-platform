# Setup Guide

## Required Accounts & Keys
1. Twilio: Account SID, Auth Token, Phone Number (for SMS)
2. Resend or SendGrid: API key (email)
3. Vercel: Token for deployments
4. Google Cloud: Project with Ads API + Business Profile API access (apply for GBP)
5. Meta: App with Marketing API access
6. Stripe: For payments
7. AI: xAI API key or OpenAI

## Compliance Checklist
- [ ] SMS: Prior consent or only to opted-in leads
- [ ] Email: Physical address, unsubscribe link
- [ ] Ad accounts: Client approval for spend
- [ ] Data privacy: GDPR/CCPA compliant storage

## Integration with Your Lead Generator
Point your lead generator webhook to: https://your-app.vercel.app/webhooks/leads

Or poll API if available.

## Deployment
- Backend: Deploy FastAPI to Vercel/Render/Railway
- Frontend dashboard: Next.js on Vercel
- Use GitHub Actions for CI

## Next Implementation Steps
1. Add real DB (Supabase)
2. Implement Twilio/Resend clients
3. Connect AI for agents
4. Build approval UI for ads/SEO changes
5. Test end-to-end with sample lead
