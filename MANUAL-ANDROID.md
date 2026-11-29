# Vyrcord Android manual builds

Vyrcord runs inside the native Android Discord client. The installer bundles the Vyrcord module and its script. Install the new installer APK for each release, then run the installer again to apply that version to Discord. The installer can use a compatible Discord APK already on your device. If it needs to download Discord itself, internet access is required.

The installer and embedded module do not check for Vyrcord updates. GitHub Actions can build an APK for manual distribution without a manifest signing PEM.

Production builds use the repository's Android keystore. If the keystore settings are incomplete, the workflow builds an APK with a temporary debug key and marks the artifact for testing. Such builds use a temporary signing key and cannot upgrade a production installation.
