# Quick start

**Before you start:** Home Assistant 2024.11 or newer and a Timer helper. Set up the panel in
the dashboard card picker. Device shutdown and notifications use separate Home Assistant automations.

## 1. Install the card

Timer Panel Card is included in the default catalog. **Marketplace is built into Home Assistant
2026.11 and newer**; on older versions, use HACS. [Open Timer Panel Card in Marketplace](https://my.home-assistant.io/redirect/hacs_repository/?owner=JustBeanie&repository=timer-panel-card&category=frontend), or:

1. Open **Marketplace** (Home Assistant 2026.11+) or **HACS** on older versions.
2. Search for **Timer Panel Card** and open it.
3. Download the card, then refresh your browser.

Can't find it yet? [Refresh the catalog or add the repository manually](troubleshooting.md#cannot-find-the-card-in-hacs).
For advanced setups that manage JavaScript resources directly, see
[manual resource installation](troubleshooting.md#manual-resource-installation).

## 2. Choose a timer

Already have a Timer helper? Select it in the next step.

Otherwise, go to **Settings → Devices & services → Helpers → Create helper → Timer**. Give it a
name such as **Kitchen** and save it.

## 3. Add the panel

1. Edit your dashboard and choose **Add card**. Open **By card** if shown, then search for **Timer Panel Card**.
   Select the card to open its visual editor.

    ![Home Assistant's By card tab with Timer Panel Card in the search results](card-picker.png)

2. Select your **Timer helper**. You can also select a **Companion entity** to show its status.
3. Save the card. The default buttons start a 15-minute timer and cancel it.

    ![Timer Panel Card visual editor with Kitchen timer selected, Idle buttons expanded, a live preview, and the Save button](visual-editor.png)

**Try it:** press **15m**. The countdown and progress bar appear, and the preset becomes **Cancel**.
Tap the header to open Home Assistant's timer controls. Press **Cancel** to return to the preset.

If you see “Custom element doesn't exist” or “Entity not found,” follow the
[troubleshooting steps](troubleshooting.md).

## Make it yours

| I want to… | Where to edit |
| --- | --- |
| Rename the panel or change its icon | Open **Appearance and warnings**. |
| Start a 30-minute timer | Open **Idle buttons → 15m**. Change the label to `30m` and the action duration to 30 minutes. |
| Offer several durations | Select **Add idle button** and set a label and duration for each preset. |
| Show my TV or fan's status | Select it under **Companion entity**. |
| Add controls while running | Open **Running buttons** and select **Add running button**. Choose an action and target. |

Adding `device` shows its status; it does not connect the timer to device shutdown. Active and
paused timers use the same running buttons. Use the header's timer dialog to pause or resume.
