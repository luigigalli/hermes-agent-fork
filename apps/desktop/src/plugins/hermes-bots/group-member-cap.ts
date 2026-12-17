/** The one seat cap every group-chat surface reads. Fork plenary canon: the gateway seats and runs
 *  16-member discussions (gateway `MAX_DISCUSSION_MEMBERS` = 16, canon faaacbbcd5; `hosted_rooms`
 *  MAX_MEMBERS = 128). Luigi's order of 19/11/2026 raises it 6 → 16 for the webinar
 *  "CHATTING BY THE HEAT SINK #2" (old cap 6). Dependency-free on purpose: `canonical-groups.ts`
 *  imports it directly, without pulling `group-chat`'s `atom` in front of every sdk-mocked test;
 *  `group-chat.ts` re-exports it for its existing consumers. */
export const GROUP_CHAT_MAX_MEMBERS = 16
