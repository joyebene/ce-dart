/* Site integrations. Every value is blank until CeDRAT supplies it.
   PUBLIC VALUES ONLY: never put API keys, access tokens or secrets in this file. */
window.CEDRAT_CONFIG = {
  formEndpoint: '',        // HTTPS URL that accepts the contact form (form service or own backend)
  newsletterEndpoint: '',  // HTTPS URL of the mailing-list signup handler
  feedEndpoint: '',        // HTTPS URL returning JSON updates (see server/social-feed.mjs)
  social: {
    facebookPageUrl: '',   // e.g. https://www.facebook.com/<your-page>
    xProfileUrl: '',       // e.g. https://x.com/<your-handle>
    instagramPostUrls: [], // links to individual public posts
    linkedinEmbedUrls: []  // the src URL from LinkedIn's "Embed this post"
  }
};
