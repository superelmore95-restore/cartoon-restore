# HOTMAGIC+ restoration spec - spec of record

Owner: Mahmoud Fathi. These are his rules for restoring the old cartoons, in his own words.
The pipeline reads this file. Nothing in a chat overrides it; a change here is a change to the work.

Source of the rules: his message of 17 Dec 2026, 20:06 EET (`phonemsg-01MA2JXSB5J637S5SM1WSDKBWG`),
his correction of 17 Dec 2026, 21:52 EET (`phonemsg-01MA2S0MNWJFWBFH68PJJP50SV`), and his restatement of
18 Dec 2026, 04:52 EET (`phonemsg-01MA3H22BD8QE9YXV46DS6R5N8`). The Arabic below is verbatim.

---

## The nine orders

**1. The palette he chose is the rule: rich, saturated colours.**
> ١. تخلي الالوان الي انا اخترتها تمشي عليها قاعدة! الوان غنية ومشبعة!

**2. The characters are the exception: their colours stay their own.**
> ٢. تستثنى الالواو الشخصيات و شعرهم و تشيرتاتهم والخ..

Skin, hair, shirts, and so on keep their natural, original colours. Characters are not recoloured.

**3. Lines are drawn at medium depth - the depth already agreed.**
> ٣. ترسم الخطوط بعمق متوسط زي الي اختارناها قبل سابق.

**4. Quality is raised as far as it can go.**
> ٤. تعلي الجودة و تحسنها على اخر ما يكون.

**5. The sound is fixed, cleaned, denoised, and delivered as Dolby.**
> ٥. تظبط الصوت و تنقيه و تشيل التشويش و تخليه Dolby.

**6. Our mark sits inside every episode, and any other mark is removed.**
> ٦. تحط بصمتنا الرقمية جوا الحلقات باسم HOTMAGIC+ و تشيل اي بصمة تاني.

**7. Every frame comes out perfect, with no errors or artefacts.**
> ٧. تتأكد ان كل الفريمات طالعة بيرفكت من غير غلطات او تشوف.

**7b. It works frame by frame - binding, stated again on 18 Dec 2026.**
> اوكي اهم حاجة تشتغل فريم فريم

> احفظ دي في قواعد الشغل عندك

Every frame is checked, and the corrections are made per shot, from that shot's own measurements.
One grade for a whole episode is not allowed. **A shot-level average applied across the episode is a
violation of this rule** - that is exactly what this rule exists to stop. Two shots that look alike
still get measured separately; a shot with no usable measurement falls back on its own terms and says
so, rather than inheriting the episode's number.

**8. Every episode is analysed, damaged or unreadable line work is repaired, and then tested.**
> ٨. تحلل كل الحلقات و تصحح اي خطوط تالفة اي حاجة مش مرسومة و تعدلها و تختبرها.

**9. A GitHub workflow with its own tools produces the work.**
> ٩. تستخدم ورك فلو جيت هاب مع ادواته وتطلع منها افضل شغل بروفيشنال.

---

## The corrections (binding, same weight as the nine)

**A. The environment is excluded from the palette rule, and must be the richest of all.**
> علط خالص! استثنى البيئة لازم افضل الوانها غنية

Read with order 1: the rich palette is the rule for the environment (backgrounds, sky, scenery, sets),
and the characters are the exception. Order 2's exception does not extend to the environment.
The first attempt flattened the environment; that is what this correction rejects.

**B. Perfection over speed.**
> انا مش عايز سرعة قد منا عايز اتقان!

No shortcut route is acceptable because it is faster. Speed is never the reason to lower a rule.

**C. Each episode is reviewed on its own colours.**
A workstream decision of 18 Dec 2026, recorded by the agent that took over the work, not a quoted message:
nothing measured on one episode carries over blindly to the next. Every episode gets its own measurement
and its own grade; a shared look is a starting point, never a substitute for the measurement.

---

## Non-negotiables around the work

- Open-source tools only.
- A free GitHub workflow. No rented GPU, no paid service, nothing bought.
- Nothing published to the platform.
- Nothing uploaded to his R2 or the site.

---

## The delivery step (added at his instruction, 21 Dec 2026)

> خلاص ضيف كا خطوة تسليم
> (his message `phonemsg-01MAAVRQRGCQQ2RBC7QBRCR45W`, 21 Dec 2026, 01:14 EET)

This is a **delivery step, not a restoration rule**. It runs after an episode has passed every rule
above and never in place of one. Order 4 still governs the work: the master is the best quality that
can be made, and the ladder is derived from it.

- The **master** is kept exactly as the pipeline produces it (1080p, CRF 15, slow preset, Dolby audio).
  It is the archive copy and is never replaced by a ladder rendition.
- At delivery, from the master and only from the master, produce the platform renditions:
  **1080p, 720p and 360p** as HLS (segments of about 4 seconds) with one master playlist, plus a
  single 1080p MP4 as the fallback file.
- Every rendition carries the same audio track as the master. No rendition is re-graded, re-coloured
  or re-watermarked; the picture decisions were already made upstream.
- Nothing is published to the platform by this step. It only produces the files. The rule that
  nothing is published until an episode is fully done still stands.
- If a rendition fails or is missing, the episode is not delivered as complete.

### When a character mask is needed

> A shot needs a mask when a single character covers more than 10 percent of the frame.
> (his decision, relayed 21 Dec 2026, message `phonemsg-01MAAXR3QY515J4KGS2PMCH70E`)

This is the rule that decides where the character mask is drawn, and it is his ruling, not a
tolerance we chose. Masks exist to keep a character's own colours out of the grade, so a shot only
needs one when the character is big enough in the frame for his colours to be the picture. Below
the line the shot is graded whole, character included, and that is correct rather than a
compromise.

His two reference cases: the table scene at 3:45 needs no isolation, with five characters whose
largest is 3.3 percent of the frame; the Bluto frame at 3:20 needs one, where he is 41.1 percent.
The rule sits between them with room on both sides. Nothing else in the nine orders changes.

### The character outline: no drawn line, on any shot

> Leave it out entirely. No line anywhere, close shots or wide.
> (his ruling of 21 Dec 2026, 10:56 EET, relayed the same minute)

No outline is drawn around a character anywhere in the look. Not on close shots, not on wide shots,
and not thinner. The mask boundary is left exactly as the composite leaves it, and where the edge
between character and background is visible it is reported and shown, never covered with a stroke.

The history matters so this is not reopened: on 21 Dec at 01:55 a 2 px black line was added to the
Bluto frame; at 10:45 he said the black line ruins the shots; at 10:47 he called the Bluto frame with
the line perfect, which raised the question of keeping it on close shots only; at 10:56 he ruled it
out entirely. **The 10:56 ruling is the one that stands.** The line is not a look option, not a
setting, and not to be offered to him again.

### Inside a mask the character comes from the source frame

The mask does not protect the graded character; it replaces it. Inside the mask the pixels are the
untouched source frame, exactly as the print has them. Outside the mask the background carries the
grade, with the saturation ceiling that keeps it from clipping. So the character's colours are the
print's colours, not the grade's.

This is how order 2 is applied. It came from an error he caught: the first version kept the graded
pixels inside the mask, so every character read orange and red. Measured on the table frame at 3:45,
saturation inside the masks is 0.337 in the source, 0.339 in the look and 0.675 in the grade.
(21 Dec 2026)

### The character is not re-lit either - the look, settled

> الغي اضائة الشخصيات، هما حلوين زي ماهما
> Cancel the character lighting, they are fine as they are.
> (his message, 21 Dec 2026, relayed the same hour)

No lighting harmonisation, no colour pull, no exposure lift inside the mask. The character is the
source frame's pixels and nothing else. The background is the only thing that carries the grade.

A harmonisation pass was built and shown on 21 Dec at three strengths (a light field from the
background applied as a gamma exposure, plus a 3 percent colour pull toward the surround); he
cancelled it the same hour. It stays out of the look pass.

**The look, settled on 21 Dec 2026:** characters exactly as the source frame, no drawn outline
anywhere, background graded rich with the saturation ceiling. That is what the look pass produces,
and the sample clip is the first thing rendered in it.

---

## What the pipeline reads

The block below is parsed by `pipeline/restore.py`. Changing a number here changes the render.
Prose above governs when it and the block disagree; the block is how the prose is applied.

```json spec-params
{
  "spec_version": "2026-12-21",
  "palette": {
    "environment_target_saturation": 0.30,
    "environment_max_gain": 1.24,
    "environment_vibrance": 0.24,
    "environment_contrast": 1.06,
    "character_max_gain": 1.06,
    "character_contrast": 1.02,
    "skin_protect": true
  },
  "lines": {
    "depth": "medium",
    "unsharp_amount": 0.45,
    "cas_strength": 0.35,
    "line_lift_gamma": 0.94
  },
  "quality": {
    "target_height": 1080,
    "scale_flags": "lanczos",
    "crf": 15,
    "preset": "slow",
    "pix_fmt": "yuv420p"
  },
  "audio": {
    "codec": "eac3",
    "bitrate": "256k",
    "channels": 2,
    "sample_rate": 48000,
    "loudness_lufs": -23,
    "true_peak_db": -2,
    "denoise": true
  },
  "watermark": {
    "text": "HOTMAGIC+",
    "corner": "bottom-right",
    "margin_px": 28,
    "height_px": 44,
    "opacity": 0.62,
    "remove_others": true
  },
  "repair": {
    "deflicker": true,
    "denoise": true,
    "deblock": true,
    "scratch_repair": true,
    "dust_repair": true
  },
  "qa": {
    "frame_by_frame": true,
    "grade_scope": "per-shot",
    "episode_wide_grade_forbidden": true,
    "check_every_frame": true,
    "artefact_thresholds": {
      "black_frame_seconds": 0.5,
      "freeze_seconds": 2.0,
      "flicker_delta": 12.0,
      "max_saturation_clip_pct": 8.0
    }
  }
}
```

The delivery ladder is a separate block so the render parameters above are never disturbed by it.

```json delivery-params
{
  "delivery_version": "2026-12-21",
  "source": "master",
  "master_replaced": false,
  "renditions": [
    {"name": "1080p", "height": 1080, "video_bitrate_kbps": 5000, "audio": "copy"},
    {"name": "720p",  "height": 720,  "video_bitrate_kbps": 2800, "audio": "copy"},
    {"name": "360p",  "height": 360,  "video_bitrate_kbps": 800,  "audio": "copy"}
  ],
  "container": "hls",
  "segment_seconds": 4,
  "master_playlist": true,
  "mp4_fallback": {"name": "1080p", "height": 1080},
  "publish": false
}
```
