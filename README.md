# Calvin and Hobbes Daily Comic Widget

An Übersicht widget that displays a different Calvin and Hobbes comic strip each day on your macOS desktop.

![Comic Widget Preview](ss.png)

## Features

- **Daily comic rotation** - Displays a new strip every 24 hours
- **Automatic updates** - Fetches the latest comic from Tumblr daily
- **Clean, centered display** - Comic-book inspired styling
- **Local caching** - Stores comics in a local folder for offline viewing
- **Customizable refresh rate**

## Prerequisites

- macOS
- [Übersicht](https://tracesof.net/uebersicht/) - A desktop widget system for macOS
- Python 3 (comes pre-installed on modern macOS)

## Installation

1. **Install Übersicht** if you haven't already:
   ```bash
   brew install --cask ubersicht
   ```
   Or download from [tracesof.net/uebersicht](https://tracesof.net/uebersicht/)

2. **Clone or download this widget**:
   ```bash
   cd ~/Library/Application\ Support/Übersicht/widgets/
   git clone https://github.com/carsumptive/Comic-Widget.git
   ```

3. **Create the comics directory**:
   ```bash
   mkdir -p ~/Pictures/CalvinAndHobbes
   ```

4. **Run the initial comic fetch** (optional):
   ```bash
   python3 ~/Library/Application\ Support/Übersicht/widgets/Comic-Widget/tumblrscrape.py
   ```

5. **Refresh Übersicht** - The widget should now appear centered on your screen

## Configuration

Open `calvinandhobbes.jsx` and modify these settings:

### Widget Position
```javascript
export const className = `
  top: 50%;         // Vertical position
  left: 50%;        // Horizontal position
  transform: translate(-50%, -50%); // Centers the widget
  ...
```

### Refresh Frequency
```javascript
export const refreshFrequency = 86400000; // 24 hours in milliseconds
// Change to 3600000 for hourly, 43200000 for 12 hours, etc.
```

### Widget Size
```javascript
width: 90%;          // Percentage of screen width
max-width: 1200px;   // Maximum width in pixels
max-height: 80vh;    // Maximum height (80% of viewport)
```

## How It Works

The widget uses two components:

1. **tumblrscrape.py** - Python script that fetches Calvin and Hobbes comics and saves them to `~/Pictures/CalvinAndHobbes/`
2. **calvinandhobbes.jsx** - React component that displays a random comic from your local collection

The scraper can be run manually or set up to run automatically via a cron job or Launch Agent.

## Manual Comic Management

You can also manually add comic strips to `~/Pictures/CalvinAndHobbes/`:

```bash
# Add your own comics
cp ~/Downloads/comic*.png ~/Pictures/CalvinAndHobbes/
```

The widget will display any `.jpg`, `.png`, or `.gif` files in this folder.

## Advanced Setup: Automatic Daily Updates

To automatically fetch new comics daily, create a Launch Agent:

```bash
# Create the plist file
cat > ~/Library/LaunchAgents/com.user.comicfetch.plist << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.user.comicfetch</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/Users/YOUR_USERNAME/Library/Application Support/Übersicht/widgets/Comic-Widget/tumblrscrape.py</string>
    </array>
    <key>StartCalendarInterval</key>
    <dict>
        <key>Hour</key>
        <integer>9</integer>
        <key>Minute</key>
        <integer>0</integer>
    </dict>
</dict>
</plist>
EOF

# Replace YOUR_USERNAME with your actual username
# Load the agent
launchctl load ~/Library/LaunchAgents/com.user.comicfetch.plist
```

This will automatically fetch new comics daily at 9 AM.

## Troubleshooting

**Widget shows "No comics found":**
- Verify that `~/Pictures/CalvinAndHobbes/` exists
- Run the Python scraper manually: `python3 tumblrscrape.py`
- Check that the directory contains image files

**Widget shows "Error loading comic":**
- Check Console.app for JavaScript errors
- Verify file permissions on the comics directory
- Try refreshing Übersicht manually

**Comics not updating:**
- The widget picks a random comic each refresh cycle
- To force a new comic, manually refresh Übersicht: Right-click menu bar icon → Refresh All Widgets

**Python script errors:**
- Ensure Python 3 is installed: `python3 --version`
- Check for required dependencies in the script

## Customization Ideas

- Change the font in `className` to match your desktop aesthetic
- Adjust `max-width` and `max-height` for different comic sizes
- Modify `refreshFrequency` to change how often the comic rotates
- Edit the box shadow and border radius for different styling

## Credits

- Built for [Übersicht](https://tracesof.net/uebersicht/) by Felix Hageloh
- Calvin and Hobbes © Bill Watterson

## License

MIT License - Feel free to modify and share!

---

**Note:** This widget is for personal use only. Please respect copyright and support the official Calvin and Hobbes collections.
