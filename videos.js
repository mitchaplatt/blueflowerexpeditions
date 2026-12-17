/* =============================================================
   SITE CONTENT: text + video list.
   Claude edits this for Mitch; you can too.

   HOW TO ADD A VIDEO
   1. Upload to YouTube as "Unlisted" with "Allow embedding" on.
      Note: once it's on this site, anyone can watch it.
   2. Copy a block in VIDEOS below, paste the link, fill in details.
   Order on the page = order in the list. featured: true = top video.
   Keep "place" at region level. Never name fragile specific sites.
   ============================================================= */

const SITE = {
  brand: "Blue Flower Expeditions",
  person: "Mitch Platt",
  email: "hello@blueflowerexpeditions.com",
  instagram: "https://instagram.com/mitchaplatt",
  instagramLabel: "@mitchaplatt",
  youtube: "",
  community: "",   // Skool group invite link. Until set, "Join the free group" buttons point to the email signup.
  signupForm: "",  // Kit form ID (the number in the form's embed link). Until set, the email signup opens an email instead.
};

const VIDEOS = [
  {
    url: "https://www.youtube.com/watch?v=yXQFfNeFjUs",
    title: "Wide Angle Reef",
    place: "Raja Ampat",
    year: "2026",
    category: "Reef",
    description: "",
    featured: true,
  },
  // ---- Template: copy for each new video ----------------------
  // {
  //   url: "https://youtu.be/PASTE_ID_HERE",
  //   title: "Name of the piece",
  //   place: "Region only, e.g. Fiji",
  //   year: "2026",
  //   category: "Reef",
  //   description: "",
  //   featured: false,
  // },
];
