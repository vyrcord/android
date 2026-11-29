# Vyrcord Android v0.2.6

Vyrcord Manager checks GitHub for newer releases. It verifies the signed manifest, the APK's SHA-256 digest and size, and the installed app's Android signing certificate before opening Android's installer. A newer signed JavaScript bundle is downloaded in the background and can load the next time the app starts. Native loader changes ship with Manager. Run the patch step again after updating Manager to use its new native loader.

## Release setup

The workflow builds a preview APK on version branch pushes. The preview uses an ephemeral manifest key, so it cannot follow the public update channel.

To enable release publishing, add the workflow to the default branch. Configure the `android-release` GitHub Actions environment with the following secrets.

- `ANDROID_INSTALLER_KEYSTORE_BASE64` contains the APK signing keystore.
- `ANDROID_INSTALLER_KEYSTORE_PASSWORD` unlocks the keystore.
- `ANDROID_INSTALLER_KEY_ALIAS` selects the APK signing key.
- `ANDROID_INSTALLER_KEY_PASSWORD` is needed if the key password differs from the keystore password.
- `ANDROID_MANIFEST_PRIVATE_KEY` contains the P-256 private key in PEM format.

Keep the APK signing certificate and manifest signing key consistent across releases. Run **Vyrcord Android signed build** with the version and enable **publish**. GitHub Actions uploads signed files to GitHub Releases, then updates the `android-builds` channel that installed clients check.
