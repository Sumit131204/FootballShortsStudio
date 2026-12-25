# Messi still | diagnostic record

No generation calls during diagnosis. This record transcribes earlier tool responses and arguments. The status files are summaries, not raw provider logs. The recorded tool calls included the paths below. The service did not say which image bytes it inspected or which signal triggered its decision.

| Attempt | Request ID | References in order |
|---|---|---|
| [Initial](status.json) · [prompt](prompt_a.txt) | b0cd55c9-ac99-40e0-8b5a-0208cbb28089 | Studio Ronaldo F for style only |
| [Photo](status_photo.json) · [prompt](prompt_photo.txt) | 31e8f1bd-9da8-4f0d-aa10-347aa84a1008 | User Messi photo codex-clipboard-4313788f-aa20-4350-864e-66a9565e9292.png, then Ronaldo F |

Both returned HTTP 400 Bad Request, type `image_generation_user_error`, code `moderation_blocked`, param null, moderation_stage `input`, categories [`public-figure`]. Sanitized message, with the per-call ID replaced by a placeholder:

> Your request was rejected by the safety system. If you believe this is an error, contact us at help.openai.com and include the request ID [request ID].

The second prompt prepended photo instructions to the first. Its inherited singular “supplied picture” wording is ambiguous when read in isolation. There is no evidence that this caused the block. [Ronaldo F](../../../ft_81c6561679094e6e97ae609acca3e29f/versions/v3/manifest_f.json) was an expression edit of E. Its PNG hash matches the manifest. Ronaldo A was also successful from text alone. Same tool, different inputs. No general rule about identities or reference counts follows from these results.

The generator skill and its workflow distinguish stills and animation. Store.decide checks animation provenance only in animation mode. The episode bridge explicitly uses animation. Research CLI previously exposed no still mode. Added research --still without changing defaults or provider behavior. A local check of identity, appearance and kit alone yielded CREATE_NEW_CHARACTER for a still and SOURCE_REFERENCE_REQUIRED for animation. Including anatomy yielded RESEARCH_REQUIRED for the missing anatomy field. This is a separate dossier gap, not a provider error. The local plan decision is not generation approval. No photo was registered as animation permission.

A user-supplied photograph may support a standalone still as a reference, subject to rights and provider acceptance. The second call already tried this. For review, contact provider support with both IDs. Do not retry automatically. No prior billing information was returned.
