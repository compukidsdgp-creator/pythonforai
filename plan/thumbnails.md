# New thumbnails with the owner's picture (asked for on 2 Jan 2027, 12:31 AM)
"Please blend my image in the thumbnails ... after doing comparative analysis of most successful channel videos with higher views ... show me one sample. and in admin show the thumbnails against all review videos."

**Study (2 Jan, `tools/yt/thumb_study.py`, official YouTube data):** 15 channels of our niche, the newest 200 uploads each, the 8 long videos with the most views against the usual view count of the same channel, and 4 weak ones. Looked at the 48 strongest and 60 weak ones.
- 46 of the 48 strongest show the teacher's face, large, mostly on the right. But most weak ones do, too: a face is the habit of the niche and makes a channel known, it does not make views alone.
- The strongest have one main word that can be read at once (Python, SQL, RAG, Claude AI), 2 to 5 words together, one of them in a box of another colour.
- One object or sign, not five. Strong contrast: yellow and black, or dark with one bright colour. A light line around the person.
- The weak ones have more small text, lists, several people, or a topic for few people.
- The topic counts most: full courses for beginners are far ahead.

**Our pattern:** dark side left with 2 to 4 very large words, one in a yellow box; one object; the owner right on yellow rays, face about 40% of the height; small brand top left; nothing important bottom right (there YouTube puts the length). Must be readable at 168 x 94. The words add something to the title and promise nothing that the video does not show.
- **His picture:** only cut out, the face is never changed, no new expression, no other clothes. The silver play button in the background of his picture stays out (it is an award of YouTube). The cut-out is not in the repository (`studio/private/`, ignored); it is made again from his picture in the chat with rembg (isnet-general-use).
- Sample: `studio/assets/thumbs/jarvis_v2_thumb.html`. **2 Jan, 5:55 AM: he wants his picture in the admin thumbnails, so all finished videos have it now (`python3 studio/owner_thumbs.py <video>`). Every new video gets one line there**, and after the start "Test & compare" in YouTube Studio with the old one.
- Ask once for 3 or 4 more photos (pointing left, smiling, surprised): the same picture on every video becomes boring.

## The word Hindi (owner's question, 2 Jan, 5:52 AM)
- No "Hindi" on the picture as a language label. It stays in the title, "(Hindi)". On the picture it stands only when Hindi is the topic (Jarvis understands Hindi).
- A video with an English or Bengali track can get its own picture for each language (YouTube, localized thumbnails, needs access to multi-language audio). The main picture has English words already, so it also serves the English track. For Bengali: a second picture with Bengali words, after his yes to the new pattern.

## Self explanatory (owner, 2 Jan, 6:02 AM) - every thumbnail must pass this
"please make the thumbnails self explanatory, one more check from your side. viewers should have a clear view or idea about the video."
1. Two lines say what the viewer gets (not one mystery word). The yellow box says what is special. Below: a REAL picture of the result, and "in Python" or "Excel" when the topic does not say it.
2. He stands smaller than in the first sample, so that the result has room. Neighbouring topics get another colour of the rays.
3. **Second check, always:** a fresh reviewer sees only the small pictures (336 x 189), no titles. He says what the video is about and how sure he is. Below 8 of 10: change it. First round 7.5 on average, second 8.0, and the weakest points were then repaired again (agent: real answer with its source; phone: brighter picture; Excel report: orange and a large clock).

