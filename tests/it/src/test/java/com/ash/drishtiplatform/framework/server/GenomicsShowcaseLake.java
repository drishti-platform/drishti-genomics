/*
 * Project Drishti · Any data. Any domain. One grammar.
 *
 * Copyright (c) 2026 Ashutosh Sinha <ajsinha@gmail.com>.
 * All rights reserved.
 *
 * PROPRIETARY AND CONFIDENTIAL.
 *
 * This file is the confidential and proprietary property of Ashutosh Sinha.
 * Unauthorised copying, use, modification, distribution or disclosure of this
 * file, via any medium, is strictly prohibited except with the express prior
 * written permission of the copyright holder.
 *
 * See the LICENSE file in the root of this repository for the full terms.
 */
package com.ash.drishtiplatform.framework.server;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.TimeUnit;

/**
 * The genomics showcase's lake, this application's own test fixture: the seven tables of the {@code genomics-showcase} pack and the seven of
 * {@code protein-engineering}, built once per test JVM from this repository's committed {@code testdata/} by the framework's lake loader
 * ({@code drishti.py lake demo}, the lake file {@code lakes/genomics-showcase.yaml}) into a folder under the test run's own directory
 * ({@link TestRun}), which the JVM removes when it ends. The framework's integration module has no such lake: the packs belong to this
 * application, so the lake does too. One lake for the JVM, and one server on it.
 */
final class GenomicsShowcaseLake {

    /** This repository. */
    static final Path APP = H2PanelEquivalence.APP;
    private static Path built;

    private GenomicsShowcaseLake() {}

    /** The folder the server's data folder is (its {@code delta/genomics-showcase} is the lake); built on the first call. */
    static synchronized Path data() {
        if (built == null) {
            try {
                built = build(TestRun.root().resolve("showcase-data"));
            } catch (IOException e) {
                throw new java.io.UncheckedIOException(e);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
                throw new IllegalStateException(e);
            }
        }
        return built;
    }

    /** The server's business date today: the last weekday up to today in New York (the committed snapshot is re-dated to it, as the framework's own test lakes are). */
    static java.time.LocalDate businessToday() {
        java.time.LocalDate d = java.time.LocalDate.now(java.time.ZoneId.of("America/New_York"));
        while (d.getDayOfWeek() == java.time.DayOfWeek.SATURDAY || d.getDayOfWeek() == java.time.DayOfWeek.SUNDAY) {
            d = d.minusDays(1);
        }
        return d;
    }

    private static Path build(Path data) throws IOException, InterruptedException {
        Path framework = Path.of(System.getProperty("drishti.framework"));
        String python = System.getProperty("drishti.python", "");
        if (python.isBlank()) {
            throw new IllegalStateException("name the Python that has the drishti_lake wheel and deltalake: -Ddrishti.python=<interpreter> (DRISHTI_PYTHON)");
        }
        Path jar;
        try (var s = Files.list(framework.resolve("lib"))) {
            jar = s.filter(p -> p.getFileName().toString().matches("drishti-server-.*-exec\\.jar")).sorted().reduce((a, b) -> b)
                    .orElseThrow(() -> new IllegalStateException("no server jar in " + framework.resolve("lib") + ": python tools/drishti.py build jar"));
        }
        Path lake = data.resolve("delta").resolve("genomics-showcase");
        Path work = Files.createDirectories(data.resolve("lake-build"));
        List<String> cmd = new ArrayList<>(List.of(python, framework.resolve("tools").resolve("drishti.py").toString(), "lake", "demo",
                "--testdata", APP.resolve("testdata").toString(), "--packs", APP.resolve("packs").toString(),
                "--lake-name", "genomics-showcase", "--lake", lake.toString(), "--data-dir", work.toString(),
                "--connectors-dir", work.resolve("connectors").toString(),
                "--only", "genomics-showcase/,protein-engineering/", "--as-of", businessToday().toString(), "--no-signal", "--jar", jar.toString()));
        ProcessBuilder pb = new ProcessBuilder(cmd).directory(framework.toFile()).redirectErrorStream(true);
        pb.environment().put("LAKE_LAKES_DIR", APP.resolve("lakes").toString());
        Path log = work.resolve("lake-demo.log");
        pb.redirectOutput(log.toFile());
        Process p = pb.start();
        if (!p.waitFor(600, TimeUnit.SECONDS)) {
            p.destroy();
            throw new IllegalStateException("the genomics showcase lake did not build in 10 minutes: " + log);
        }
        if (p.exitValue() != 0 || !Files.isDirectory(lake.resolve("genomics-showcase").resolve("study-gene"))) {
            String text = Files.readString(log);
            throw new IllegalStateException("the genomics showcase lake did not build from testdata/: " + text.substring(Math.max(0, text.length() - 1500)));
        }
        return data;
    }
}
