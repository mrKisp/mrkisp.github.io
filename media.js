/*
  Add screenshots, GIFs, and MP4 clips here after placing the files under assets/media/.

  Each gallery is an array inside window.PORTFOLIO_MEDIA:
    sloppy   -> Sloppy Dungeon
    identity -> Project Identity Forge
    quick    -> Quick, Hide the Booze!
    solarian -> Solarian

  Supported entries:
    { type: "image", src: "assets/media/sloppy/room.webp", alt: "Describe the image", caption: "Room design" }
    { type: "gif", src: "assets/media/sloppy/combat.gif", alt: "Describe the action", caption: "Combat loop" }
    { type: "video", src: "assets/media/sloppy/boss.mp4", poster: "assets/media/sloppy/boss.webp", alt: "Describe the clip", caption: "Boss fight" }
    { type: "youtube", id: "YOUTUBE_VIDEO_ID", poster: "assets/media/sloppy/gameplay-poster.webp", alt: "Describe the clip", caption: "Gameplay video" }

  "cover" uses the same src/alt/caption fields as "image". Keep file names lowercase
  and avoid spaces for easier URLs. The first item is shown when the page loads.
*/
window.PORTFOLIO_MEDIA = {
  sloppy: [
    {
      type: "youtube",
      id: "G7Oo46WxifE",
      poster: "assets/media/sloppy/gameplay-poster.webp",
      alt: "Open the Sloppy Dungeon closed-beta gameplay clip",
      caption: "Closed-beta gameplay clip"
    },
    {
      type: "image",
      src: "assets/media/sloppy/sloppy-escaped.png",
      alt: "Sloppy Dungeon completed-run screen showing score, a talisman unlock, and the option to keep going",
      caption: "A successful dungeon run / score, rewards & progression"
    },
    {
      type: "image",
      src: "assets/media/sloppy/sloppy-died.png",
      alt: "Sloppy Dungeon end-of-run results after a player defeat",
      caption: "End-of-run results"
    }
  ],
  identity: [
    {
      type: "image",
      src: "assets/media/identity-forge/combat-prototype.webp",
      alt: "Project Identity Forge combat prototype with a visualized attack volume around the player and on-screen action buttons",
      caption: "Combat prototype / attack-volume visualization & action UI"
    },
    {
      type: "image",
      src: "assets/media/identity-forge/dialogue-prototype.webp",
      alt: "Project Identity Forge dialogue prototype: a tour guide asks the player a question with Yes and No response options",
      caption: "Dialogue prototype / character conversations & response choices"
    }
  ],
  quick: [
    {
      type: "image",
      src: "assets/media/quick/quick-title.png",
      alt: "Cover for Quick, Hide the Booze!",
      caption: "Title card for Quick, Hide the Booze!"
    },
    {
      type: "youtube",
      id: "wonXplRT9ao",
      poster: "assets/media/quick/quick-kitty.png",
      alt: "Open the Quick, Hide the Booze! release trailer",
      caption: "Release trailer"
    }
  ],
  solarian: [
    {
      type: "image",
      src: "assets/media/solarian/cover-solarian.png",
      alt: "Cover for Solarian",
      caption: "Title card for Solarian"
    }
  ]
};
