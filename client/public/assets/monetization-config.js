/*!
 * Billboard Slots: centralized monetization config.
 * Edit this ONE file to plug in payments, a form webhook, or change the contact email.
 *
 * 1) Contact email: change "contactEmail" below.
 *    To change the public contact email, edit contactEmail on the next line of the config object.
 * 2) Stripe Payment Links: paste full https://buy.stripe.com/... URLs into stripeLinks.
 *    When a link is filled in, the matching "Proceed to Checkout" button appears automatically:
 *      brandCampaignDeposit  -> /book/  (brands and agencies paying a campaign deposit)
 *      agencyProMonthly      -> /pricing/ and /book/ (agencies on the partner desk plan)
 *      featuredCreatorBoost  -> /list-your-slot/ and /pricing/ (creators boosting a slot)
 * 3) Form webhook: paste any Formspree, Zapier, n8n, Make or CRM webhook URL into webhookUrl.
 *    Form submissions on /book/ and /list-your-slot/ then POST JSON there and show a live confirmation.
 *    Leave it empty and forms fall back to a prefilled email, PDF, JSON download and share link.
 * 4) Fees and planning ranges: marketplaceFeePct and creatorRatePlanning drive the calculators.
 */
(function (root) {
  var config = {
    contactEmail: "hello@billboardslots.com",

    stripeLinks: {
      brandCampaignDeposit: "",
      agencyProMonthly: "",
      featuredCreatorBoost: ""
    },

    webhookUrl: "",

    marketplaceFeePct: 15,

    currency: "USD",

    tiers: {
      creators: {
        name: "Creators: List Background Slots",
        listingFee: 0,
        feeNote: "Free to list. A 15% marketplace fee applies only when a slot is booked.",
        optionalBoost: "Featured Slot Boost (optional)"
      },
      brands: {
        name: "Brands & Sponsors: Book Creator Slots",
        selfServe: "Self-serve campaign brief with a transparent 15% platform fee on creator payouts",
        managed: "Managed multi-creator campaign, scoped from your brief"
      },
      agencies: {
        name: "Agencies: Multi-Brand Partner Desk",
        partnerDesk: "Multi-client campaign planning, consolidated billing and custom creator rosters"
      }
    },

    // Illustrative planning ranges in USD per 1,000 average views for a background slot.
    // These are planning assumptions shown to users, not quotes or market studies.
    creatorRatePlanning: {
      lowCpmPerThousandViews: 3,
      highCpmPerThousandViews: 8,
      slotTypeMultiplier: {
        "logo-panel": 1,
        "product-placement": 1.25,
        "branded-set": 1.5,
        "full-background": 1.75
      },
      platformMultiplier: {
        youtube: 1.2,
        tiktok: 0.8,
        instagram: 0.9,
        twitch: 1,
        podcast: 1.1,
        other: 1
      }
    }
  };

  root.BS_MONETIZATION = config;
})(typeof window !== "undefined" ? window : globalThis);
