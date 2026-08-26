import type { Metadata, Site, Socials } from "@types";

export const SITE: Site = {
  TITLE: "Philliph Drummond",
  TAGLINE: "Designing systems at the edge of cryptography, identity, and infrastructure.",
  DESCRIPTION:
    "Portfolio and writing of Philliph Drummond — design, product, and the protocols underneath.",
  EMAIL: "hello@philliphdrummond.com",
  LOCATION: "Brooklyn, NY",
  NUM_POSTS_ON_HOMEPAGE: 3,
  NUM_PROJECTS_ON_HOMEPAGE: 3,
};

export const HOME: Metadata = {
  TITLE: "Philliph Drummond — Portfolio",
  DESCRIPTION:
    "Selected work and writing on cryptography, infrastructure, and product design.",
};

export const WORK: Metadata = {
  TITLE: "Work",
  DESCRIPTION:
    "Selected projects — design systems, protocol interfaces, and infrastructure tooling.",
};

export const WRITING: Metadata = {
  TITLE: "Writing",
  DESCRIPTION:
    "Notes on design, cryptography, and the protocols that connect them.",
};

export const ABOUT: Metadata = {
  TITLE: "About",
  DESCRIPTION:
    "Background, principles, and how to get in touch.",
};

export const SOCIALS: Socials = [
  {
    NAME: "GitHub",
    HREF: "https://github.com/oilsinwater",
  },
  {
    NAME: "Are.na",
    HREF: "https://www.are.na/philliph-drummond",
  },
  {
    NAME: "LinkedIn",
    HREF: "https://www.linkedin.com/in/philliphdrummond/",
  },
];