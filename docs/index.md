---
title: Timer Panel Card
template: home.html
hide:
  - toc
  - navigation
---

<h1 class="cover"><img src="sunrise.webp" width="1942" height="809" alt="Timer Panel Card for Home Assistant"></h1>

<section class="preview" id="demo" markdown="1">
<div markdown="1">

## Try the countdown

Start a kitchen timer, pause it, or cancel it to bring the presets back. Choose **15 sec** to see the progress bar change color before the timer ends.

[Install the card](quick-start.md){ .md-button .md-button--primary }
[Copy an example](examples.md){ .md-button }

</div>
<div>
<div id="simulator"><img src="card.svg" alt="Running and idle timer panels"></div>
<p class="note">Local preview · No Home Assistant connection<span id="message" role="status"></span></p>
</div>
</section>

## Set up your dashboard

Use a Timer helper (`timer.*`) in Home Assistant 2024.11 or later. The card displays and controls the timer. To switch off a device or send a notification when time runs out, [add an automation](examples.md#what-happens-when-the-timer-ends).

- [Choose a timer and add the panel](quick-start.md) in the visual editor.
- [Customize the controls](configuration.md#buttons) for idle and running timers.
- [Troubleshoot missing buttons, timers, and resources](troubleshooting.md).
