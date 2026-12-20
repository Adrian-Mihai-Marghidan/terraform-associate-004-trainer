# Session handoff contract

Actual continuity lives in `private/SESSION_HANDOFF.md`.

At a lesson checkpoint or the user's "checkpoint" request, record:
- date/time and timezone;
- active lesson and objective IDs;
- actual CLI version or "not checked";
- simulator implementation/setup, provider source/version, active learner lab/store/state paths, and last actual learner command;
- last agent-run lesson plan: command/flags, lab path, observed result, and pending learner interpretation; retain the automatic-plan and conditional-clear workflow without requesting a duplicate learner run;
- ongoing teaching preferences, including a concrete AzureRM counterpart and comparison for every azuresim example, independent of optional Floci execution;
- selected practice environment and reason; for Floci, its separate lab/state, emulator version, endpoint/profile/config paths, resource ownership and known/unknown restart status;
- optional Floci bridge disposition (recommended, deferred, in progress, or completed with learner evidence);
- last verified observation and evidence path;
- work still unexecuted or unfinished;
- any unresolved error;
- next single action;
- due reviews and unanswered questions.

At resumption, read the handoff and progress before asking the learner to restate history.
Never substitute conversational memory for recorded results.
The default handoff starts with lesson 00.1 and no completed objectives.
Use [PRACTICE_ENVIRONMENTS.md](PRACTICE_ENVIRONMENTS.md) to recover the intended route. Recover the required simulator before core lifecycle practice; for the optional Floci comparison, follow [FLOCI_INTEGRATION.md](FLOCI_INTEGRATION.md) and inspect API/state after a possible restart. Keep development acceptance evidence separate from learner results and preserve the existing private backup of records plus associated state/storage.
