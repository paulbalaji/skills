# Build and image caching

The goal is to make routine edits invalidate only the work they actually
affect. Start with the Dockerfile and the CI command that builds the image.
Inspect build targets, contexts, platforms, arguments and cache configuration.
Use plain progress output or an existing build trace to see which stages
rerun and which step dominates a representative rebuild.

## Narrow the inputs

- Separate dependency download, install and code generation, compilation,
  bundling, and runtime assembly where their inputs differ. Copy each stage's
  minimum complete inputs. Install hooks and generators may read compiler
  config, patches, workspace settings, and schemas before compilation.
- Key package fetch by the files that determine resolution and fetched content.
  Keep installs frozen. Use an offline install only when its previous stage
  provides every required package and the full build succeeds from an empty
  builder cache. A download cache mount can still help on a lockfile edit.
- Build the needed workspace package and its real dependency closure. Isolate
  runtime tools and system packages from source, config, migrations, and data
  they never read. Use `.dockerignore` to reduce the transferred build context while
  preserving all inputs used by the actual CI invocation.
- Use independent final-image copies where supported, such as `COPY --link`
  with BuildKit. Check destination symlinks, ownership, modes, and packaged
  paths. Put metadata-only settings after filesystem work when the filesystem
  steps have no dependency on them.
- Scope mutable cache mounts to compatible toolchains and platforms. Consider
  whether a locked mount serializes otherwise independent image builds. Check
  that files carried into the image are self-contained after the mount goes away.

## Measure edit workloads

Hold the target, platform, builder resources, tool versions, base digests,
build arguments, and export mode constant. Seed each revision from its own
unedited baseline. Apply the same isolated edit to each. Include a no-op
rebuild and representative changes to source, the dependency lockfile,
manifest metadata, and runtime-only inputs. Include cold builds when they
matter to the workload or are needed to validate cache independence.

Report paired wall times with the timing boundary, sample count, and any
unexpected misses. Explain changes with observed executed steps, downloads,
or bytes transferred. Keep full compressed image size and compressed bytes
in new layer digests separate. New layer bytes quantify potential reuse
against the corresponding unedited image. Registry transfer also depends on
which blobs the destination already has. Preserve size, cold-path, or cache
miss regressions when they affect the decision.

## Verify the shipped image

Build the image through its normal CI path on a target platform. Check the
runtime user, entrypoint, and relevant packaged files or native libraries.
Run the packaged entrypoint with safe inputs and networking disabled where
feasible. Use a bounded startup or assert a specific expected refusal that
can only occur after the code under test loads. When adding a gate for a
reproduced failure, restore the faulty input or stage order in a disposable
build and show that the same gate rejects it. Keep any build-only check out
of the runtime image and make the final target depend on its success.

## Copy-paste prompt

```text
Review my Dockerfile and optimise it for layer caching. Minimise invalidation
so small changes don't force full rebuilds.

Trace the normal CI build and pin a baseline. Keep expensive work keyed to
its real inputs, including install hooks and code generation. Compare the
same warm edits and a no-op rebuild, show wall time and work rerun, and report
compressed image size. Verify a cold build and the packaged entrypoint on a
target platform. Show the tradeoffs and exact verification commands.
```
