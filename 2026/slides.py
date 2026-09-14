import marimo

__generated_with = "0.24.0"
app = marimo.App(
    width="full",
    css_file="slides.css",
    layout_file="layouts/slides.slides.json",
)


@app.cell
def _():
    import marimo as mo

    from slide_content import content_slide

    def chapter_transition(current):
        chapters = (
            (2, "任务怎样被组织？", "谁负责收尾"),
            (3, "任务怎样真并行？", "在哪里执行"),
            (4, "任务怎样共享状态？", "谁能看、谁能改"),
        )
        items = "".join(
            '<li class="chapter-transition-item'
            f'{" is-current" if number == current else ""}">'
            f"<h1>{question}</h1><p>{hint}</p></li>"
            for number, question, hint in chapters
        )
        return mo.Html(
            '<nav class="chapter-transition" aria-label="三个问题">'
            f"<ol>{items}</ol></nav>"
        )

    return chapter_transition, content_slide, mo


@app.cell(hide_code=True)
def cover_warmup(mo):
    backgrounds = {
        name: mo.image(f"public/bg-{name}.png")
        for name in ("cover", "content", "collaboration")
    }
    background_urls = {
        name: image.text.split("src='", maxsplit=1)[1].split("'", maxsplit=1)[0]
        for name, image in backgrounds.items()
    }
    fonts = {
        "sans": mo.image("public/fonts/noto-sans-sc-variable.otf"),
        "serif": mo.image("public/fonts/lora-variable.ttf"),
    }
    font_urls = {
        name: font.text.split("src='", maxsplit=1)[1].split("'", maxsplit=1)[0]
        for name, font in fonts.items()
    }
    player = mo.audio("public/ai.flac")
    player = mo.Html(
        player.text.replace(
            "<audio ",
            '<audio class="warmup-player" loop preload="metadata" '
            'aria-label="暖场音乐：小虎队《爱》" ',
            1,
        )
    )
    clock = mo.iframe(
        """
        <script>
        let cleanup = () => {};
        const initFrame = parent.requestAnimationFrame(() => {
          const root = frameElement?.closest(".warmup");
          const slide = root?.closest("section");
          const audio = root?.querySelector(".warmup-player");
          const animations = [...(root?.querySelectorAll(".warmup-word") ?? [])]
            .flatMap((word) => word.getAnimations());
          if (!slide || !audio || !animations.length) return;

          let frame = 0;
          let spaceStarted = !audio.paused;
          const sync = () => {
            const time = audio.currentTime * 1000;
            animations.forEach((animation) => { animation.currentTime = time; });
          };
          const tick = () => {
            frame = 0;
            sync();
            if (!audio.paused && audio.isConnected) {
              frame = parent.requestAnimationFrame(tick);
            }
          };
          const start = () => {
            spaceStarted = true;
            if (!frame) tick();
          };
          const stop = () => {
            if (frame) parent.cancelAnimationFrame(frame);
            frame = 0;
            sync();
          };
          const handleSpace = (event) => {
            if (
              event.code !== "Space"
              || event.altKey
              || event.ctrlKey
              || event.metaKey
              || event.shiftKey
              || !slide.classList.contains("present")
            ) return;

            event.preventDefault();
            event.stopImmediatePropagation();
            if (event.repeat) return;

            if (!spaceStarted) {
              spaceStarted = true;
              void audio.play().catch(() => { spaceStarted = false; });
              return;
            }
            parent.document.querySelector(".navigate-right")?.click();
          };

          audio.addEventListener("playing", start);
          audio.addEventListener("pause", stop);
          audio.addEventListener("seeked", sync);
          parent.document.addEventListener("keydown", handleSpace, true);
          cleanup = () => {
            stop();
            audio.removeEventListener("playing", start);
            audio.removeEventListener("pause", stop);
            audio.removeEventListener("seeked", sync);
            parent.document.removeEventListener("keydown", handleSpace, true);
          };
          sync();
          if (!audio.paused) start();
        });
        addEventListener("unload", () => {
          parent.cancelAnimationFrame(initFrame);
          cleanup();
        }, { once: true });
        </script>
        """,
        width="0",
        height="0",
    )
    clock = mo.Html(
        clock.text.replace(
            "<iframe ",
            '<iframe aria-hidden="true" tabindex="-1" ',
            1,
        )
    )
    mo.Html(f"""
    <style>
      @font-face {{
        font-family: "PyCon Sans";
        font-style: normal;
        font-weight: 100 900;
        font-display: block;
        src: url("{font_urls["sans"]}") format("opentype");
      }}
      @font-face {{
        font-family: "PyCon Serif";
        font-style: normal;
        font-weight: 400 700;
        font-display: block;
        src: url("{font_urls["serif"]}") format("truetype");
      }}
      :root {{
        --slide-background-cover: url("{background_urls["cover"]}");
        --slide-background-content: url("{background_urls["content"]}");
        --slide-background-collaboration: url("{background_urls["collaboration"]}");
      }}
    </style>
    <div class="warmup">
      <div class="warmup-copy">
        <span class="warmup-assistive">AI 与爱</span>
        <div class="warmup-words" aria-hidden="true">
          <span class="warmup-word warmup-ai">AI</span>
          <span class="warmup-word warmup-love">爱</span>
        </div>
      </div>
      <div class="warmup-audio">
        {player}
      </div>
      {clock}
    </div>
    """)
    return


@app.cell(hide_code=True)
def cover_title(mo):
    mo.Html("""
    <div class="cover-title">
      <span
        class="fragment custom cover-title-step cover-title-step-good"
        data-fragment-index="0"
        aria-hidden="true"
      ></span>
      <span
        class="fragment custom cover-title-step cover-title-step-final"
        data-fragment-index="1"
        aria-hidden="true"
      ></span>
      <p class="cover-title-bridge" aria-hidden="true">
        <span class="cover-title-ai">AI</span>
        <em class="cover-title-good">for Good</em>
      </p>
      <div class="cover-title-final">
        <div class="cover-title-copy">
          <h1 class="cover-title-main">让我们自由自在地并发</h1>
          <p class="cover-title-subtitle">
            对并发运行时、数据共享边界与结构化并发范式演进的系统性探讨
          </p>
        </div>
        <p class="cover-title-byline">
          <span class="cover-title-author">王宏府</span>
          <span class="cover-title-role">语言与文字工作者</span>
        </p>
      </div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def chapter_one_eva(mo):
    eva_not_armor = mo.image(
        "public/eva_not_armor_large.png",
        alt="EVA 原图：没错，那不是装甲",
    )
    eva_restraint = mo.image(
        "public/eva_restraint_large.png",
        alt="EVA 原图：是我们为了压制 EVA 本来力量所安装的拘束器",
    )
    not_restraint = mo.image(
        "public/python_not_restraint.png",
        alt="EVA 梗图：没错，那不是拘束器",
    )
    armor = mo.image(
        "public/python_armor.png",
        alt="EVA 梗图：是我们为了保护 Python 所安装的装甲",
    )
    mo.Html(f"""
    <div class="eva-sequence r-stack">
      <div class="eva-pair fragment fade-out" data-fragment-index="0">
        {eva_not_armor}
        {eva_restraint}
      </div>
      <div class="eva-pair fragment" data-fragment-index="0">
        {not_restraint}
        {armor}
      </div>
    </div>
    """)
    return


@app.cell(hide_code=True)
def chapter_01_timeline(content_slide):
    content_slide("01-timeline")
    return


@app.cell(hide_code=True)
def chapter_transition_2(chapter_transition):
    chapter_transition(2)
    return


@app.cell(hide_code=True)
def chapter_02_01_pause(content_slide):
    content_slide("02-01-pause")
    return


@app.cell(hide_code=True)
def chapter_02_02_wait(content_slide):
    content_slide("02-02-wait")
    return


@app.cell(hide_code=True)
def chapter_02_03_ownership(content_slide):
    content_slide("02-03-ownership")
    return


@app.cell(hide_code=True)
def chapter_02_04_taskgroup(content_slide):
    content_slide("02-04-taskgroup")
    return


@app.cell(hide_code=True)
def chapter_transition_3(chapter_transition):
    chapter_transition(3)
    return


@app.cell(hide_code=True)
def chapter_03_04_parallel(content_slide):
    content_slide("03-04-parallel")
    return


@app.cell(hide_code=True)
def chapter_03_01_processes(content_slide):
    content_slide("03-01-processes")
    return


@app.cell(hide_code=True)
def chapter_03_02_interpreters(content_slide):
    content_slide("03-02-interpreters")
    return


@app.cell(hide_code=True)
def chapter_03_03_threads(content_slide):
    content_slide("03-03-threads")
    return


@app.cell(hide_code=True)
def chapter_transition_4(chapter_transition):
    chapter_transition(4)
    return


@app.cell(hide_code=True)
def chapter_04_01_boundaries(content_slide):
    content_slide("04-01-boundaries")
    return


@app.cell(hide_code=True)
def chapter_04_01a_local(content_slide):
    content_slide("04-01a-local")
    return


@app.cell(hide_code=True)
def chapter_04_01b_transfer(content_slide):
    content_slide("04-01b-transfer")
    return


@app.cell(hide_code=True)
def chapter_04_01c_immutable(content_slide):
    content_slide("04-01c-immutable")
    return


@app.cell(hide_code=True)
def chapter_04_02_race(content_slide):
    content_slide("04-02-race")
    return


@app.cell(hide_code=True)
def chapter_04_04_refcounts(content_slide):
    content_slide("04-04-refcounts")
    return


@app.cell(hide_code=True)
def chapter_04_04b_deferred_counting(content_slide):
    content_slide("04-04b-deferred-counting")
    return


@app.cell(hide_code=True)
def chapter_04_05a_gc_heap(content_slide):
    content_slide("04-05a-gc-heap")
    return


@app.cell(hide_code=True)
def chapter_04_05_memory_gc(content_slide):
    content_slide("04-05-memory-gc")
    return


@app.cell(hide_code=True)
def chapter_04_06_containers(content_slide):
    content_slide("04-06-containers")
    return


@app.cell(hide_code=True)
def chapter_04_07_extensions(content_slide):
    content_slide("04-07-extensions")
    return


@app.cell(hide_code=True)
def chapter_05_summary(content_slide):
    content_slide("05-summary")
    return


@app.cell(hide_code=True)
def chapter_05_outlook(content_slide):
    content_slide("05-outlook")
    return


@app.cell(hide_code=True)
def chapter_05_02_bocpy(content_slide):
    content_slide("05-02-bocpy")
    return


@app.cell(hide_code=True)
def collaboration_thanks(mo):
    qr_code = mo.image(
        "public/blog-qr.svg",
        alt="博客二维码：https://blog.wh2099.com",
    )
    thanks_player = mo.audio("public/ai.flac")
    thanks_player = mo.Html(
        thanks_player.text.replace(
            "<audio ",
            '<audio class="thanks-player" preload="metadata" '
            'aria-label="答谢页音乐：小虎队《爱》" ',
            1,
        )
    )
    music_clock = mo.iframe(
        """
        <script>
        const initFrame = parent.requestAnimationFrame(() => {
          const root = frameElement?.closest(".thanks");
          const slide = root?.closest("section");
          const audio = root?.querySelector(".thanks-player");
          if (!root || !slide || !audio) return;

          let timer = 0;
          let active = false;
          const reset = () => {
            if (timer) clearTimeout(timer);
            timer = 0;
            audio.pause();
            audio.currentTime = 0;
          };
          const cancelTimer = () => {
            if (timer) clearTimeout(timer);
            timer = 0;
          };
          const handleSpace = (event) => {
            if (
              event.code !== "Space"
              || event.altKey
              || event.ctrlKey
              || event.metaKey
              || event.shiftKey
              || !slide.classList.contains("present")
            ) return;

            event.preventDefault();
            event.stopImmediatePropagation();
            if (event.repeat) return;
            cancelTimer();
            audio.pause();
          };
          const update = () => {
            const present = slide.classList.contains("present");
            if (present === active) return;
            active = present;
            if (!active) {
              reset();
              return;
            }
            reset();
            audio.volume = 0.1;
            timer = setTimeout(() => {
              timer = 0;
              if (!slide.classList.contains("present")) return;
              void audio.play().catch(() => {});
            }, 5000);
          };

          const observer = new MutationObserver(update);
          observer.observe(slide, { attributeFilter: ["class"] });
          audio.addEventListener("play", cancelTimer);
          parent.document.addEventListener("keydown", handleSpace, true);
          update();
          addEventListener("unload", () => {
            observer.disconnect();
            audio.removeEventListener("play", cancelTimer);
            parent.document.removeEventListener("keydown", handleSpace, true);
            reset();
          }, { once: true });
        });
        addEventListener("unload", () => {
          parent.cancelAnimationFrame(initFrame);
        }, { once: true });
        </script>
        """,
        width="0",
        height="0",
    )
    music_clock = mo.Html(
        music_clock.text.replace(
            "<iframe ",
            '<iframe allow="autoplay" aria-hidden="true" tabindex="-1" ',
            1,
        )
    )
    mo.Html(f"""
    <div class="thanks">
      <div class="thanks-copy" role="group" aria-labelledby="thanks-title">
        <p class="thanks-kicker">感谢聆听</p>
        <div class="thanks-conclusion">
          <h1 class="thanks-title" id="thanks-title">
            <span>让我们</span>
            <span>自由自在地并发</span>
          </h1>
        </div>
      </div>
      <a
        class="thanks-qr"
        href="https://blog.wh2099.com"
        target="_blank"
        rel="noopener noreferrer"
        aria-label="访问博客：blog.wh2099.com"
      >
        <span class="thanks-qr-image">{qr_code}</span>
        <span class="thanks-url">blog.wh2099.com</span>
      </a>
      <div class="thanks-audio">{thanks_player}</div>
      {music_clock}
    </div>
    """)
    return


if __name__ == "__main__":
    app.run()
