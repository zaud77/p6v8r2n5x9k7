# Android 17 GKI 6.18

Run **6.18.21 AOSP GKI** from Actions to build the ARM64 4 KiB baseline. The build checks the kernel release, architecture and embedded configuration before packaging the result.

The default run compiles and verifies the baseline. When private delivery is configured, turn off **Compile and verify without delivering a private ZIP** to save the raw kernel image and checksum manifest. Device-specific installers and optional kernel changes require separate validation.
