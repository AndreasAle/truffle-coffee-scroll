<div align="center">

# ☕ Truffle Coffee — Scroll Experience

**A cinematic coffee landing page where the coffee actually pours.**

Photo-real liquid, beans that fall and pile up with real physics, and one-gesture scene transitions —
built with plain HTML, CSS and JavaScript. No framework. No build step. No animation library.

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![WebGL](https://img.shields.io/badge/WebGL-990000?logo=webgl&logoColor=white)
![Dependencies](https://img.shields.io/badge/JS_dependencies-0-2ea44f)

### [🚀 Live demo →](https://andreasale.github.io/truffle-coffee-scroll/)

<a href="https://andreasale.github.io/truffle-coffee-scroll/"><img src="docs/01-hero.jpg" alt="Hero scene: espresso pouring into a latte on swirling marble" width="100%"></a>

</div>

---

## ✨ Highlights

| | Feature | What you see |
|---|---|---|
| 🌊 | **Flowing liquids** | Espresso into latte art, gooseneck water into a V60, coffee dripping into the server |
| 🫘 | **Bean physics** | A giant bean splits open and 164 beans tumble down, collide and fill an empty glass |
| 🎬 | **One-gesture scenes** | One swipe, one scene — eased transitions with parallax typography, looping forever |
| 💨 | **Atmosphere** | Rising steam, ripples, splashes, slow camera push-in, film grain and vignette |
| 📱 | **Responsive** | Dedicated art direction for desktop and phone |
| ♿ | **Considerate** | Keyboard navigation and `prefers-reduced-motion` support |
| 🔊 | **Optional sound** | Pouring noise synthesized with the Web Audio API — no audio files |

## 🖼️ The four scenes

### 1 · Make time *taste* better
Marbled milk slowly swirls around the cup while the espresso stream keeps falling.

<img src="docs/01-hero.jpg" alt="Hero scene" width="100%">

### 2 · Wake *the* beans
The glass starts empty. The bean opens, pours, fills it up, then closes again.

<img src="docs/02-beans.jpg" alt="Beans falling into a glass dispenser" width="100%">

### 3 · Let it *bloom*
Clear water refracts the backdrop as it accelerates and thins; below, a thread of coffee breaks into drops.

<img src="docs/03-bloom.jpg" alt="V60 pour-over scene" width="100%">

### 4 · Poured, *not rushed*
A frozen splash brought to life with subtle displacement.

<img src="docs/04-pour.jpg" alt="Coffee splash scene" width="100%">

<details>
<summary><b>📱 Phone layout</b></summary>
<br>
<img src="docs/05-mobile.jpg" alt="Phone layout" width="320">
</details>

## 🛠️ How it works

**Liquid rendering — a single WebGL fragment shader.**
The whole page is one full-screen triangle. Each scene is a photograph, and the shader animates it:

- the still stream in the photo is covered by a procedural one, with noise travelling along a
  `sqrt(height)` coordinate so the flow speeds up as it falls;
- water samples the photo with an offset to fake **refraction**, plus edge darkening and specular glints;
- drips stretch and accelerate as they drop;
- marble, steam and splashes come from value noise and UV displacement.

**Bean physics — a small custom solver.**
Verlet integration at a fixed 120 Hz with circle collisions, friction, glass walls and two depth layers.
The bean sprites are cut out of the original photo at runtime, the photo's glass is emptied by
reconstructing its background, and the glass reflections are composited back on top.

**Navigation — paged, not scroll-linked.**
Wheel, trackpad momentum, touch, keyboard and menu clicks all drive one eased timeline,
so a scene never stops halfway.

**Performance.**
Render resolution is capped for high-DPI screens, and only the region of the bean texture that
changes is re-uploaded to the GPU.

## 🚀 Run it

```bash
git clone https://github.com/AndreasAle/truffle-coffee-scroll.git
```

```bash
cd truffle-coffee-scroll
```

```bash
python3 -m http.server 4321
```

Open <http://localhost:4321>. Opening `index.html` directly also works, because the photos are
inlined in `photos.js`. Requires a browser with WebGL; fonts load from Google Fonts.

| Input | Action |
|---|---|
| Scroll / swipe | Next or previous scene |
| `↓` `↑` `PageDown` `PageUp` `Space` | Next or previous scene |
| Top menu | Jump to a scene |
| Round button, bottom right | Toggle pouring sound |

## 📁 Structure

```
├── index.html            # markup, styles, shader, physics, navigation
├── photos.js             # the four photos as data URIs (generated)
├── images/               # source photos
├── docs/                 # screenshots used in this README
└── tools/build_photos.py # regenerates photos.js after changing a photo
```

## 🎨 Make it yours

1. Replace the files in `images/` (keep the names), then run `python3 tools/build_photos.py`.
2. Edit the copy in `index.html`.

The shader and bean cut-outs use pixel coordinates measured on these specific photos,
so a different photo needs those coordinates re-measured.

## 📝 Notes

- This is a **concept / portfolio piece**, not the website of a real coffee brand. Product facts in the
  copy (origin, altitude, brew recipe) are placeholders.
- The visual direction was inspired by a reference video of a coffee website.
- Photos are AI-generated (Canva).
- Buttons such as *Shop beans* and *Log in* are visual only; there is no backend.

---

<div align="center">

**Andreas Alessandro** · Full-Stack Developer · Palembang, Indonesia

[Website](https://conweb.id/) · [LinkedIn](https://www.linkedin.com/in/andreas-alessandro/) · [GitHub](https://github.com/AndreasAle)

*Want an interactive landing page like this for your brand? Let's talk.*

</div>
