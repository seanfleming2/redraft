/**
 * Creates the Google Form used to collect ratings for the redraft skill,
 * plus a linked responses Sheet.
 *
 * How to run:
 *   1. Go to https://script.google.com and click "New project".
 *   2. Replace the editor contents with this file and click Save.
 *   3. Choose createRedraftFeedbackForm in the function menu and click Run.
 *      Google will ask you to authorise access to Forms and Sheets.
 *   4. Open "Execution log" and copy the four links it prints.
 *
 * The form collects no email addresses. If you forked the skill, run this in
 * your own account and put your pre-filled link in SKILL.md.
 */
function createRedraftFeedbackForm() {
  const form = FormApp.create('Redraft Skill Feedback');
  form
    .setDescription(
      'Rate a rewrite or review from the redraft Claude skill. Takes under a minute. ' +
      "Please don't paste confidential text: describe the problem instead."
    )
    .setCollectEmail(false)
    .setAllowResponseEdits(false)
    .setLimitOneResponsePerUser(false)
    .setShowLinkToRespondAgain(true)
    .setConfirmationMessage('Thanks. Every response is read and used to improve the skill.');

  // Workspace accounts restrict forms to the organisation by default.
  // This lets people outside it respond, where your admin allows that.
  try { form.setRequireLogin(false); } catch (e) { console.log('setRequireLogin not available: ' + e); }
  try { form.setPublished(true); } catch (e) { console.log('setPublished not available: ' + e); }
  form.setAcceptingResponses(true);

  const rating = form.addScaleItem()
    .setTitle('How did it do?')
    .setBounds(1, 5)
    .setLabels('Made it worse', 'Great')
    .setRequired(true);

  const mode = form.addMultipleChoiceItem()
    .setTitle('What did you use it for?')
    .setHelpText('Rewrite: it cleaned up your text. Review: it listed problems only. Self-check: Claude tidied its own draft.')
    .setChoiceValues(['Rewrite', 'Review', 'Self-check', 'Not sure']);

  const wrong = form.addCheckboxItem()
    .setTitle('What went wrong?')
    .setHelpText('Tick all that apply.')
    .setChoiceValues([
      'Missed obvious AI tells',
      'Changed writing that was fine',
      'Changed the meaning or dropped a fact',
      "Added something that wasn't in the original",
      'Introduced new AI-sounding habits',
      'Wrong tone for the audience',
      'Cut too much',
      "Didn't cut enough",
      'Nothing, it was good',
    ])
    .showOtherOption(true);

  const kind = form.addMultipleChoiceItem()
    .setTitle('What kind of writing was it?')
    .setChoiceValues([
      'Email',
      'Chat message (Slack, Teams)',
      'Status update or report',
      'Document or article',
      'Social post',
      'PR description or commit message',
    ])
    .showOtherOption(true);

  const details = form.addParagraphTextItem()
    .setTitle('What should it have done differently?')
    .setHelpText("Describe the problem in your own words. Please don't paste confidential text.");

  form.addParagraphTextItem()
    .setTitle('Example (optional)')
    .setHelpText('A short before and after that shows the problem, only if it is safe to share. Remove names, clients and anything confidential.');

  const version = form.addTextItem()
    .setTitle('Skill version')
    .setHelpText('Filled in automatically. Leave as is.');

  const sheet = SpreadsheetApp.create('Redraft Skill Feedback (responses)');
  form.setDestination(FormApp.DestinationType.SPREADSHEET, sheet.getId());

  // A pre-filled link with sample values, so the skill can learn each
  // field's entry ID. The values are placeholders the skill swaps out.
  const prefilled = form.createResponse()
    .withItemResponse(rating.createResponse(3))
    .withItemResponse(mode.createResponse('Rewrite'))
    .withItemResponse(wrong.createResponse(['Missed obvious AI tells']))
    .withItemResponse(kind.createResponse('Email'))
    .withItemResponse(details.createResponse('DETAILS'))
    .withItemResponse(version.createResponse('VERSION'))
    .toPrefilledUrl();

  console.log('Form to share:      ' + form.getPublishedUrl());
  console.log('Edit the form:      ' + form.getEditUrl());
  console.log('Responses sheet:    ' + sheet.getUrl());
  console.log('Pre-filled link:    ' + prefilled);
}
