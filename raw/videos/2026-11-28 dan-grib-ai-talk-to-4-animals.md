---
source: https://www.youtube.com/watch?v=DSbr7_8QEgY
author: Dan Grib
channel: https://www.youtube.com/@DanGrib
title: "AI Is Learning to Talk to 4 Animals, and One Just Talked Back"
clipped: 2026-11-29
published: 2026-11-28
type: youtube
duration: "8:30"
transcript: YouTube auto-generated captions (ASR, en-orig), via yt-dlp json3; no creator captions
note: live on-camera narrator (Chris judges it not AI-generated, unlike the other three animal videos); cites primary papers
sources_listed_in_description:
  - "Elephant name-like calls, Nature Ecology & Evolution 2024: https://doi.org/10.1038/s41559-024-02420-w"
  - "AI that learned sperm whale clicks, Royal Society Open Science 2026: https://doi.org/10.1098/rsos.250829"
  - "Vowels in sperm whale codas, Open Mind 2025: https://pmc.ncbi.nlm.nih.gov/articles/PMC12594577/"
  - "DolphinGemma, Google 2025: https://blog.google/technology/ai/dolphingemma/"
  - "Zebra finches talking with an AI, bioRxiv 2026 (v1): https://www.biorxiv.org/content/10.64898/2026.02.12.705387v1"
---

[0:00] For as long as we've been sharing the
[0:01] planet with animals, we've wondered what
[0:03] they're actually saying. And for most of
[0:06] history, the best we could do was guess.
[0:09] But AI is now trying to work it out for
[0:11] real. And so far, it's making progress
[0:14] on four animals, each one a step closer
[0:17] to talking back. All the way up to one
[0:19] that actually did.
[0:23] The paper that first got me curious
[0:25] about how AI is learning to understand
[0:27] animals was this one from Kenya, which
[0:30] suggests a rumble like this one
[0:33] is one elephant calling another by its
[0:35] name. To figure that out, the scientists
[0:38] had to go out into the field and record
[0:40] hundreds of rumbles from wild African
[0:43] elephants, labeling each one with who
[0:46] made it, who it was meant for, and what
[0:48] was going on at the time. Then they had
[0:51] to train an AI model on those
[0:53] recordings. But because AI can't
[0:55] actually hear sounds and only
[0:57] understands numbers, they encoded the
[1:00] sound waves into a long string of
[1:02] numbers, just like this one. They fed
[1:04] nearly 500 of those labeled strings into
[1:07] the model in what's known as supervised
[1:10] learning. And sure enough, when they
[1:12] gave it a rumble he had never heard
[1:14] before, the AI could tell who it was
[1:17] meant for far better than chance. That
[1:20] was a pretty exciting result, though it
[1:23] was a lot of trouble to get since
[1:25] someone had to follow those elephants
[1:27] around and do the tedious work of
[1:29] labeling everything by hand, which took
[1:31] decades. But another team of scientists
[1:34] reckoned there was a better way.
[1:37] Their idea is all laid out in this paper
[1:40] from UC Berkeley and Project CETI. What
[1:43] they wanted to know if AI could do
[1:45] without the labels and pick out
[1:47] something like an alphabet in the clicks
[1:49] of sperm whales. If you drop a
[1:51] microphone into the sea of the Caribbean
[1:54] island of Dominica where they live, what
[1:57] comes back is lots of whales clicking
[1:59] over each other at once, mixed with all
[2:01] the other noise of the ocean. To make
[2:04] sense of all that mess, the scientists
[2:06] had to pick the clicks out of those
[2:08] recordings themselves, one whale at a
[2:11] time, until they were left with
[2:13] individual units called codas. One
[2:16] single coda sounds like this,
[2:18] and two whales having a chat sounds like
[2:21] this.
[2:25] By the way, this is a real conversation
[2:27] between a sperm whale called Pinchy and
[2:30] one of her friends swimming nearby. In
[2:32] the end, they had about 2,200 of those
[2:36] codas, all ready to be run through an AI
[2:38] model. But unlike the previous group of
[2:41] scientists, this team didn't label the
[2:43] data, which makes it a kind of
[2:46] unsupervised learning, where the AI had
[2:48] to do two jobs, making whale-like codas
[2:52] on its own and judging whether each one
[2:54] sounded real or fake, going back and
[2:57] forth between the two until it got
[2:59] really good. Scientists then studied how
[3:02] the AI went about making those codas to
[3:05] see what he thought was important and
[3:07] what wasn't. Some of it they already
[3:10] knew mattered, like how many clicks are
[3:12] there and how evenly they're spaced, but
[3:15] the AI also cared about what the clicks
[3:17] themselves sound like, which nobody had
[3:19] really paid much attention to before.
[3:22] But when they dug into that, they
[3:24] discovered those clicks behave a lot
[3:26] like our vowels, just much, much slower.
[3:29] And so far, they've found two of them,
[3:32] the A and the I. Since those two are
[3:35] basically the first two letters of their
[3:37] alphabet ever discovered, we could call
[3:39] it a pretty big deal. But if you ask any
[3:42] of these scientists what Pinchy was
[3:44] actually saying to her friend, they
[3:47] still couldn't tell you. And that's
[3:48] because they've worked out the sound but
[3:50] not the meaning, which is way harder to
[3:53] crack.
[3:55] Even so, a group of scientists called
[3:57] the Wild Dolphin Project teamed up with
[3:59] Google to try and build an AI that could
[4:02] talk to dolphins, which are easily one
[4:04] of the smartest animals on the planet.
[4:07] Exactly like with the elephants and the
[4:09] whales, the scientists first had to
[4:11] gather a bunch of data, and they've been
[4:13] at it every summer since 1985,
[4:16] swimming with the same community of wild
[4:19] spotted dolphins in the Bahamas and
[4:21] recording the sounds they make. There
[4:23] are squawks for when they fight, buzzes
[4:26] for when they flirt, and whistles for
[4:28] calling each other by name. That's
[4:30] pretty much all the scientists have
[4:32] managed to figure out in 40 years of
[4:34] listening, which isn't a lot. And if
[4:37] they trained an AI on labels added by
[4:39] hand, the way they did with the
[4:41] elephants, or on sounds picked out by
[4:43] hand, the way they did with the whales,
[4:45] they'd hit the same limit, which is that
[4:48] the AI could only learn from what we
[4:50] picked up ourselves. And with an animal
[4:52] living in a completely different
[4:54] environment, there's no telling how much
[4:56] we've missed, but chances are it's a
[4:58] lot. So this time, the scientists handed
[5:01] decades of recordings to an AI Google
[5:04] built called Dolphin Gemma, and let it
[5:06] take one, stop it partway through, and
[5:09] guess which sound the dolphin makes
[5:11] next, then play on to see if he got it
[5:13] right. And after setting itself that
[5:15] quiz over and over again, he started to
[5:18] get a feel of how dolphin sounds fit
[5:20] together. To use the AI out at sea, the
[5:22] divers wear a little underwater computer
[5:25] that plays whistles the scientists made
[5:27] up for things the dolphins love playing
[5:29] with, like scarves and seaweed, while
[5:31] the AI listens for a dolphin copying one
[5:35] back. And the dolphins do copy them a
[5:38] couple of hundred times in the first few
[5:40] summers, though that's hardly a
[5:42] surprise. Since back in the '60s, a
[5:44] researcher got a dolphin to say
[5:46] something close to hello Margaret in
[5:48] English. So copying a made-up whistle in
[5:51] their own squeaky range isn't that big a
[5:53] deal.
[5:54] Whether it's English or a made-up
[5:56] whistle, copying us isn't the same as
[5:59] answering back. But there's an animal
[6:01] that actually did. We'll have to take a
[6:03] little detour a lab in Montreal to say
[6:06] it.
[6:07] So these adorable little birds are
[6:10] called zebra finches, and over the past
[6:12] few years, about 20 females have been
[6:14] the subject of a study run by McGill
[6:17] University in Montreal and the Earth
[6:19] Species Project. The first thing these
[6:22] scientists did was pair them up in cages
[6:24] side by side with a barrier in between
[6:27] so they could hear but not see each
[6:29] other and just let them chat while the
[6:31] microphones were rolling. They recorded
[6:34] each pair a couple of days at a time
[6:36] before switching the pairs around until
[6:38] they ended up with over 830,000
[6:41] calls. Upon analyzing them, they found
[6:44] these birds answer nearly a half of
[6:46] their partners' calls, often within a
[6:49] third of a second, and they even shape
[6:52] the chance to feed the call they're
[6:53] answering, a bit like we pick up on
[6:56] someone's tone. To find out which of
[6:58] those mattered most, they swapped one of
[7:01] the birds for a speaker playing calls
[7:03] from a bird she'd never met. And while
[7:05] she did answer it, she was much slower
[7:08] about it and never as chatty as she was
[7:10] with a real bird, which was the first
[7:13] clue that the timing of an answer might
[7:15] be what matters most. So when it came to
[7:18] building the AI, the team had to design
[7:20] it to do three jobs. First, listen out
[7:23] for every call, then guess what sound a
[7:26] real finch would make next, and most
[7:28] importantly, to answer live with the
[7:32] timing and the rhythm of a natural
[7:34] conversation. Once it was ready, they
[7:37] put it behind the speaker and tried it
[7:39] on 11 of the birds. And while they were
[7:42] slow to warm up to it, by the end of the
[7:44] second day, they were answering it just
[7:47] as often as they'd answer another finch.
[7:50] It wasn't quite as quick of the mark as
[7:52] a real bird, coming in a split second
[7:55] later, but that was close enough to keep
[7:57] the birds chatting and count as a basic
[8:00] two-way conversation in real time.
[8:03] Unfortunately though, what any of those
[8:05] calls meant is still a mystery to the
[8:07] scientists and to the AI. But if they
[8:10] ever crack it, they could walk away with
[8:12] a $10 million prize. There's obviously
[8:15] competition from other labs as well. And
[8:18] while nobody knows who'll get there
[8:20] first, whoever does will almost
[8:22] certainly need AI to do it. So if you
[8:24] want to know when that happens, poke the
[8:27] button.
