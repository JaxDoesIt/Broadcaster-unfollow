# Minecraft26.70 protocol candidate

This candidate applies the official protocol update from upstream release167,
commit985f4463cd46fc90363dbfe26fead946b3523c56, to the exact reviewed798d8b3
Release160 base plus MCGateway cleanup, nonce diagnostics, transactional network
reliability and optional counts overlays. It is a targeted protocol backport;
it does not claim to incorporate every upstream161-167 change or replace our
friend-management behavior with a new implementation.

The exact three-file change switches to Bedrock_v2259, the matching codec and
network dependency versions, and the Geyser extension API value from the official
commit. Before/after SHA256 guards preflight all inputs before any write and
refuse drift, missing files and symlinks. Reapplication is idempotent.

Builds retain all existing Java cleanup/interleaving/nonce/configuration/network/
counts proofs and actual shaded-JAR counts checks. New protocol-source tests
verify guarded application and zero partial writes on failure. CI publishes only
an immutable commit-named candidate; no stable/test channel, bot, account or
production configuration is changed by publication.

Image upstream-release remains160 to identify the unchanged reviewed cleanup
control contract; separate protocol-source-release167, protocol-source-sha and
target-minecraft26.70 labels state what was updated. Build number167 identifies
the advertised protocol candidate, not a wholesale rebase of every upstream
change. Production use still requires actual-image identity, canary join and
transfer, exact rollback, stopped Watchtower and the canonical staged controller.
