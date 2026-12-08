package com.rtm516.mcxboxbroadcast.core;

import java.util.Arrays;

/** Actual shaded artifact check; never constructs a session or authenticates. */
public final class Protocol2670Proof {
    public static void main(String[] args) {
        int protocol = Constants.BEDROCK_CODEC.getProtocolVersion();
        String minecraft = Constants.BEDROCK_CODEC.getMinecraftVersion();
        if (protocol != 2259 || !minecraft.matches("^(?:1\\.)?26\\.70(?:\\.\\d+)?$")) {
            throw new AssertionError("Wrong Minecraft protocol/version: " + protocol + "/" + minecraft);
        }
        for (String name : new String[]{"mcgatewayFriendStateV2", "mcgatewayFriendRemoveV2"}) {
            if (Arrays.stream(FriendManager.class.getDeclaredMethods()).noneMatch(method -> method.getName().equals(name))) {
                throw new AssertionError("Reviewed cleanup method missing: " + name);
            }
        }
        System.out.println("Protocol2670Proof PASS: Minecraft=" + minecraft + " protocol=" + protocol + "; reviewed cleanup methods retained; no authentication/network/session started");
    }
}
