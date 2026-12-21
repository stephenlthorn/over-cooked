# Support escalations linked to 9.0 merge requests
# Excerpts from the support tracker, 2027-04-05.

## SUP-4388 - Editor crashes on notes with big tables
Status: Resolved in 8.6.2
Customer impact: 31 tickets. Workaround before the fix was to open the note on the web.

## SUP-4471 - Images show as gray boxes on other devices
Status: Partially resolved
2027-03-30, engineering note: !1158 fixes this for images under 20 MB. Images over 20 MB added from Android still fail to upload because of the Android uploader's chunk limit, so they still show as gray boxes on other devices. That part is tracked in INK-3310 and is not in 9.0.
Support macro for >20 MB Android images until then: add the image from desktop or web instead.

## SUP-4520 - Search ignores accented characters
Status: Fix merged (!1196), target 9.1

## SUP-4102 - Notes sorted wrong after rename
Status: Resolved in 8.5.0
