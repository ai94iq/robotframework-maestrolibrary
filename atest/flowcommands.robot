*** Settings ***
Documentation     Flow commands as keywords, on Android Settings.
Resource          resource.resource
Suite Setup       Open Application    ${SETTINGS}    clear_state=True
Suite Teardown    Close All Applications


*** Test Cases ***
Swipe And Tap Inside An Element
    Swipe From Element    id=android:id/content    UP
    Swipe From Element    id=android:id/content    DOWN    point=50%,30%    duration=400ms
    Tap Element At    id=android:id/content    50%,5%

Random And Pasted Text Reach The Field
    Click Element    id=com.android.settings:id/search_action_bar
    Input Random    Email
    Paste Text    pasted7
    Input Random    Number    length=6
    ${text}=    Get Text    id=com.google.android.settings.intelligence:id/open_search_view_edit_text
    Should Match Regexp    ${text}    @.*pasted7[0-9]{6}$

Bad Arguments Fail Before Maestro Runs
    Run Keyword And Expect Error    ValueError: Direction must be one of*    Swipe From Element    id=x    north
    Run Keyword And Expect Error    ValueError: *applies to Text and Number*    Input Random    Email    length=3
