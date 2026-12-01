# Android 17 GKI 6.18

Run **6.18.21 AOSP GKI** from Actions to build the ARM64 4 KiB baseline. The build checks the kernel release, architecture and embedded configuration before packaging the result.

The default run saves a verified PYB110 AnyKernel3 ZIP privately. Enable **Compile and verify without delivering a private ZIP** for a validation-only run.

The default fast build runs the official kernel target and checks its image and symbol table directly. Turn fast build off to run the full distribution target. Both modes reuse a protected build cache for matching inputs. Enable **Refresh the build cache after this build** to save a fresh snapshot.
