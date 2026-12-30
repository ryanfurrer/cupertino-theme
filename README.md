# Cupertino Theme

Unofficial macOS-style theme for T3 Code.

> [!IMPORTANT]
> This is an independent, unofficial project. It is not affiliated with, endorsed by, or maintained by T3 Tools, Inc. or Apple Inc.

![macOS Floating in light mode](screenshots/macos-floating-light.png)
![macOS Floating in dark mode](screenshots/macos-floating-dark.png)

The pictures are mock-ups with sample content, drawn with the theme's own CSS. The real app will differ in places.

## Themes

| Theme | Sidebar | File |
| --- | --- | --- |
| macOS Floating | A rounded panel inset from the window edge | [`themes/macos-floating.json`](themes/macos-floating.json) |
| macOS | Full height, [flush with the window](screenshots/macos-light.png) | [`themes/macos.json`](themes/macos.json) |

Both include light and dark modes, and:

- Apple-style continuous corners on buttons, fields, rows and message bubbles
- one blue throughout, with neutral gray hover and pressed states
- redrawn interface icons
- translucent menus, unless Reduce Transparency is on
- support for Reduce Motion and Increase Contrast

## Install

1. Download the latest [macOS Floating](https://github.com/ryanfurrer/cupertino-theme/releases/latest/download/macos-floating.json) or [macOS](https://github.com/ryanfurrer/cupertino-theme/releases/latest/download/macos.json) theme.
2. In T3 Code, open the Appearance settings and choose **Add theme**.
3. Import the file, or paste its contents.
4. Select the theme for both light and dark mode.

To undo it, select another theme in the same place. You can then remove this one.

T3 Code doesn't update imported themes. To get a newer version, download it from [Releases](https://github.com/ryanfurrer/cupertino-theme/releases/latest) and import it again. To hear about new versions, choose **Watch → Custom → Releases** on this page.

### Optional: two-line sidebar rows

With this on, a thread's issues and pull requests move to a quiet second line, which leaves more room for the title. Working and Done show as symbols, and statuses that need you keep their words. These are T3 Code settings, so the theme can't turn them on for you.

1. In Settings, search for **Boring sidebar (group by project)** and turn it on.
2. Turn on **Two-line folder rows**, which appears just below it.
3. To hide the agent logo, search for **Sidebar thread rows** and move the agent item to the hidden items. Threads with nothing else to show then stay on one line.

## Compatibility

Made for the macOS desktop app and last built against `0.1.19-nightly.20261228.6939`. The theme relies on the app's internal markup, so an update can break parts of it. If something looks off, please open an issue with your app version and a screenshot.

## Make changes

Edit the files in `src/`, then run:

```sh
python3 build.py
```

This rebuilds both files in `themes/`. It needs Python 3.9 or later and nothing else.

| Path | Contents |
| --- | --- |
| `src/theme.json` | Colors for light and dark |
| `src/css/base.css` | Corners, buttons, surfaces, text and motion |
| `src/css/polish.css` | Alignment and small adjustments |
| `src/css/floating.css` | The floating sidebar |
| `src/icons/` | Interface icons, named after the Lucide icons they replace |

To release, add a `## vX.Y.Z` section to `CHANGELOG.md`, commit, then push a matching tag. GitHub Actions publishes both themes with those notes.

## License

[MIT](LICENSE). The interface icons are original drawings, not Apple's SF Symbols. T3 Code and macOS are trademarks of their respective owners and are named here only to say what the theme works with.
