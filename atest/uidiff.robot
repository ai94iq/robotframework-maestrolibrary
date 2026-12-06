*** Settings ***
Documentation     UI diff against a saved view hierarchy, on Android Settings.
Resource          resource.resource
Suite Setup       Open Application    ${SETTINGS}
Suite Teardown    Close All Applications


*** Test Cases ***
Baseline Is Written When Missing And Matches Afterwards
    ${baseline}=    Set Variable    ${OUTPUT DIR}${/}uidiff${/}settings.hierarchy.json
    Remove File    ${baseline}
    Source Should Match Baseline    ${baseline}
    File Should Exist    ${baseline}
    Source Should Match Baseline    ${baseline}

Changed Screen Fails With The Difference
    ${baseline}=    Save Source    ${OUTPUT DIR}${/}uidiff${/}settings.hierarchy.json
    Press Keycode    3
    Run Keyword And Expect Error    *differs from baseline*    Source Should Match Baseline    ${baseline}
