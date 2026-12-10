# Ruins Run

A portrait, touch-first pixel-art arcade flyer with 34 original creatures. Web, Android, iPhone and iPad.

- `outputs/` – the game (static site, installable and playable offline)
- `android/` – Android project
- `ios/` – one Xcode project for iPhone and iPad
- `tools/` – scripts that draw the creatures, icons and launch screens

## Run locally

Needs Node.js 20 or later.

```bash
npm install
npm run serve      # http://localhost:4173
```

## Deployment

Every push to `main` publishes `outputs/` to GitHub Pages and rebuilds the apps. Downloads are under **Releases > Ruins Run test build**.

When you change anything in `outputs/`, also raise the `CACHE` version at the top of `outputs/sw.js`. Otherwise returning players keep the old version.

## Android

The APK in Releases is a test build for direct installation. Each build is signed with a temporary test key, so uninstall the old one before installing a newer one (this clears the saved best score).

For Google Play, run `npm install && npx cap sync android && npx cap open android`, then use **Build > Generate Signed Bundle / APK** with your own key.

## iPhone and iPad

Needs a Mac with Xcode.

```bash
npm install && npx cap sync ios && npx cap open ios
```

Choose your team under **Signing & Capabilities**, then run it on a device, or use **Product > Archive** for TestFlight and the App Store (paid Apple Developer account).
