# Android 17 GKI 6.18

Run **6.18.21 AOSP GKI** from Actions to build the ARM64 4 KiB baseline. The build checks the kernel release, architecture and embedded configuration before packaging the result.

The default run saves the raw kernel image, configuration and checksum manifest privately after verification. Enable **Compile and verify without delivering a private ZIP** for a validation-only run. Device-specific installers and optional kernel changes require separate validation.
