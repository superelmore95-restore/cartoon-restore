# Standing rules for the cartoon restore work

Set by the user, relayed through Main. These override convenience.

1. No money at all. No GPU rental, no paid service, no donation, no premium tier. Do not plan around it or ask again.
2. Nothing is published. Publishing happens only on his explicit word.
3. Nothing below 1080 is downloaded or kept, for NEW downloads. Clarified by the user through Main at 05:33 on 17 Dec: the rule governs new downloads only, and what we already hold stays. All 25 archive.org originals stay where they are, including the 640x480 ones. Any new 360 or sub-1080 download is measured, recorded, then deleted. Never substitute 720 for a missing 1080.
4. His colour sliders are applied verbatim, with no softening folded in. Offer a softened variant only as a separate switch.
5. No working around rate limits, paywalls or a site's stated terms.
6. No visible watermark anywhere on the picture. The HOTMAGIC+ mark lives inside the file, not on top of the frames - he does not want a watermark drawn over the image ("مش عايز واتر مارك!! عايز علامة رقمية جوا الملف نفسه"). Any other party's watermark is still removed wherever it appears, and dlbunny.com stays cancelled completely (user, 17 Dec 2026 05:23 EET: "cancel this site completely, with its files"): no downloads from it, ever, for any title, unless he names it again himself, and every file that came from it was deleted.
7. youtubetoolkit.com (https://youtubetoolkit.com/tools/en/video-downloader-4k) is the named source for the rest of the playlist, as a standing daily job: try every day until every episode is downloaded, take only what the site's own free allowance gives that day, never work around its limit, its captcha or a premium prompt, and report to Main after each run. 1080 only. From 17 Dec 2026 this job lives on the long-lived task agent agent-01MA10TJ32GESA5SZ5ZMVDMKH6 (daily 09:00 Cairo); this task agent no longer fetches and must not run that job in parallel.
8. The playlist copies are the master source now. Keep every one of them safe and durable; do not delete or overwrite them.

9. The work runs on the GitHub workflow with its tools: the workflow is a rule. Nothing counts as final unless it came out of the GitHub workflow, and no work starts until it runs. That makes the workflow the gate for anything called final; a local run is a test bed only, never the deliverable.

10. Every finished episode produces one HLS output carrying all the quality renditions for streaming, plus a single mp4 file for download. The mp4 is not optional: the app's download path writes the body to <id>.mp4.enc and rejects anything whose first bytes are not an mp4 ftyp box, so an HLS playlist can never be the download.

11. Every finished version carries our ownership inside the file: the copyright, owner, year and episode name in the file's metadata, plus a recorded hash of each delivered file, and each new version is registered for copyright through the official route. Two things follow and both are binding: the metadata goes in at the encode, so it is part of every output the workflow produces, and nothing visible is added to the picture - a frame from our output must look exactly like the graded frame, with no logo on it.

12. Once the workflow is ready, choose the strongest tools available for the job - open source only - and work frame by frame to the highest professional quality. Speed is not a goal: never trade quality for time.
13. Audio is restored to the same standard as the picture: noise, hum and crackle removed, range widened and tonally balanced as far as the source allows, normalised for streaming; never invent frequencies the source does not have. Two versions are produced for each episode - a natural clean one and a processed modern one - and the one he approves becomes the standard for all 19.
14. Everything leaves at a professional standard. The bar is a commercial OTT streaming platform, not a test and not a draft: if a frame, a sound or a file is not professional, it does not ship. (user, 20 Dec 2026: "ابدأ شغل وتذكر عايزين احترافية")

## His eight colour sliders (17 Dec 2026), applied verbatim

    Exposure     4
    Highlights   -15
    Contrast     -14
    Brightness   -31
    Saturation   53
    Vibrance     100
    Tint         -16
    Sharpness    30

Mapping to ffmpeg, as delivered and shown to him:

    eq=gamma=1.03:contrast=0.93:brightness=-0.06:saturation=1.53,
    curves=all='0/0 0.72/0.69 1/0.95',
    vibrance=intensity=1.0,
    colorbalance=gm=-0.08,
    unsharp=5:5:0.5

Full chain used for the 1080 playlist master (Spree Lunch sample):

    deflicker=mode=am:size=10,hqdn3d=2:1.5:5:4,
    <his grade above>,
    colorlevels=rimin=0.012:gimin=0.012:bimin=0.012,cas=0.3

Audio fix (playlist master, 44.1k stereo AAC 128k at source):

    highpass=f=70,afftdn=nr=12:nf=-30,loudnorm=I=-16:TP=-1.5:LRA=11
    then aac 192k, 48 kHz, stereo

No upscale: a 1920x1080 master is already at 1080 and a 4K upscale adds no real detail.

## Grade status (17 Dec 2026, 05:33)

The eight values are his, verbatim. The first mapping into ffmpeg is on hold: it
drives half the frame to full chroma (measured saturation p50 0.996, chroma
clipping 16.5% of pixels, green and blue medians crushed to 23 and 0) which is
not the look he saw on his iPhone. Numbers are in the comparison, not the values.
A second, tunable chain is being fitted against his own screenshot when it arrives.

Measurement tool: /downloads/popeye/tools/measure.py IMG [IMG2 ...]

## Repository condition (user, 17 Dec 2026)

He approved a public GitHub repo for this work with one condition, in his words:
"make it public and work on it; after we finish the work, delete it."

So: the repo is public, every episode file, artifact and release asset lives inside
that repo's scope, and when the work is finished the repo is deleted, which deletes
all of it. Cleanup is one action: delete the repository. No secrets in it, and its
workflow runs only on workflow_dispatch, never on push.



## Two layers per title (Main, 17 Dec 2026)

Every title produces two files, and they are not alternatives.

  master   the crf 18 render through the frozen chain. This is the thing we never
           want to redo. Grain costs bitrate and that is accepted: a 1938 print
           came out at 17 Mbps and 946 MB, and disk is not the constraint.
  stream   derived from the master, no re-grade: libx264 crf 21 preset medium,
           audio copied, faststart. Target 5 to 8 Mbps for this material. This is
           what the app and the site serve.

If a stream still lands above about 8 Mbps at crf 21, report it and look at the
grain rather than the setting.

## The render queue

The queue, what is done and which title is next, lives in QUEUE.md next to this file. A run that starts cold reads that first. The scripts are in tools/: render_title.sh renders one title end to end, pershot.py builds the per-shot filter graph, cast.py and caststage.py are the measurement and the gate.

## Cast correction, and the per-shot pass (17 Dec 2026)

Added because a raw archive print carries its own colour error, and the frozen
chain above deliberately has no white balance. It is a separate stage, gated so
it cannot touch material that is already right.

Where it sits: after the clean-up, before the tone stage. Never after.

1. Measurement. Coherent 64x64 blocks, sampled only in their inner half, on the
   SOURCE frame. Bright blocks are those with mean luma over 150. Two numbers:
   `nearest`, the channel spread of the least chromatic bright block, and
   `spread`, the channel spread of the mean of the five least chromatic ones.
   Spread is max channel mean minus min channel mean, in 0-255 units.

2. The gate. Three outcomes, and the distinction is load bearing:
   - `correct`  nearest <= 30, spread >= 20, at least 15 bright blocks
   - `neutral`  a confident measurement that says the shot is already neutral,
                so the gain is exactly 1.0
   - `unconfident` no bright blocks, fewer than 15, or nearest > 30: there is no
                white reference in the shot, so it cannot be measured
   A neutral shot NEVER inherits another shot's gain. Only an unconfident shot,
   and any shot shorter than one second, inherits the previous shot's gain. The
   first version let neutral shots inherit and a 15 percent correction cascaded
   across forty seconds of correct material.

3. The correction. Per-channel linear gain from the bright-block mean, capped at
   20 percent. No curves, no cross-channel mixing, no saturation change.

4. Per-shot, for 480 sources. Cuts from ffmpeg scene detection at threshold 0.3
   (`select='gt(scene,0.3)'`), which fires on hard cuts and not on motion. One
   gain per shot, measured once at 40 percent into the shot, held for the whole
   shot. Nothing adapts inside a shot. Rebuild the filter graph as
   scale=-2:1080:flags=lanczos first, then the clean-up, then split by shot,
   trim and apply each shot's gain, concat, then the tone stage.

5. The fifteen HD originals do NOT get this stage. They go through the plain
   chain. It is only for 480 sources.

Measured on the two reference episodes:
  Spree Lunch (636x476, cast print): 83 shots, 18 corrected, 45 neutral at 1.0,
    16 unconfident inheriting, 4 short inheriting. Worst cast 46.3 units.
  Greek Mirthology (640x480, neutral print): 105 shots, 0 corrected, every shot
    exactly 1.0, so the stage is a no-op on the whole episode.

Code: look/caststage.py (decide, filter_for), look/cast.py (cast_blocks).

## The look is FROZEN: the parts chain (17 Dec 2026)

The v3 LUT is SUPERSEDED and must not be used. So are v1 and v2. All three
`cartoon_look_v*.cube` files are dead: v1 cast a magenta wash, v2 clipped 10.2
percent of the frame, and v3 was over-fitted to one frame and, seen across six
frames, tinted the neutrals cyan and pushed the greens neon. Do not fit another
LUT and do not tune these parts again without Main asking.

The frozen look is a chain of measured parts, one chain for every episode:

1. video clean-up (stills omit deflicker):
   deflicker=mode=am:size=10,
   hqdn3d=2:1.5:5:4,
   deblock=filter=weak:block=8,
   deband=1thr=0.02:2thr=0.02:3thr=0.02:range=16:blur=1
   NEVER put deflicker in a single-frame still extraction: with no temporal
   window it crushes the frame (measured 146/72/0 -> 51/0/0).
2. luma-only tone, in YUV so hue cannot rotate:
   format=yuv444p,
   lutyuv=y='clip(255*pow(val/255,0.952),0,255)',
   lutyuv=y='if(gt(val,180),180+(val-180)*0.85,val)'
3. colour: hue=s=1.10   (a true chroma multiplier, hue-preserving)
4. sharpen: unsharp=5:5:0.35   (luma only)
5. highlight clamp: format=gbrp,
   lutrgb=r='clip(val,0,252)':g='clip(val,0,252)':b='clip(val,0,252)'
6. audio: highpass=f=70, afftdn=nr=12:nf=-30, loudnorm=I=-16:TP=-1.5:LRA=11,
   out aac 192k 48k stereo

There is NO global white balance. A per-channel gain or black point that
neutralises one pale surface tints every other neutral surface in the frame, and
these prints carry two populations: on frame 01 the neutral blocks measure
(194,198,194) spread 4.5 while the pale pixels as a whole measure (190,208,209)
spread 19. Removing the anchor is what got the tint out.

Measured on the six agreed frames (harness: look/harness5.py, results:
look/testset_result.json):

    frame  hue shift  chroma p95 rise  clipping  white spread  grey spread
    01        0.95        +0.013         0.00%       7.2           7.2
    02        1.32        -0.005         0.00%       n/a           4.7
    03        0.91        +0.007         0.00%       7.2           n/a
    04        1.36         0.000         0.00%       n/a           n/a
    05        0.75         0.000         0.00%       n/a           n/a
    06        0.47         0.000         0.00%       n/a           n/a

White and grey are measured per surface: 64x64 blocks sampled in their inner
half, a white surface being bright and already neutral in the SOURCE, a grey
surface mid-tone and neutral in the source. n/a means the frame has no surface
that is neutral in the source, so there is no neutral reference to protect.

Bright-pixel consistency across the five frames that have one: mean luma 197-211,
channel means within 25 units of each other (the pale content differs per frame:
sky on one, shirt on another).
