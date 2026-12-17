# Gemara coverage check

What happens at exactly **71.0%** if one coverage check accepts equality and another requires a higher value? This offline demo follows that disagreement through seven linked Gemara documents, from guidance to an audit finding.

[Download the standalone demo](https://raw.githubusercontent.com/Ironankit525/gemara-coverage-check/main/Gemara-PoC.html) or [download the repository ZIP](https://github.com/Ironankit525/gemara-coverage-check/archive/refs/heads/main.zip). Save the HTML file and open it locally.

![Coverage results with a disagreement at 71.0%](docs/before.png)

This example accompanies Ankit Kumar’s Winter 2027 Gemara application. It is a draft for discussion. The SDK comparisons are modelled in isolation. All results, roles, inputs and timestamps in the seven JSON documents are illustrative. No Gemara release was assessed. The files do not state an adopted project policy.

## Run the interactive proof of concept

Open `Gemara-PoC.html` in a modern browser. The application is self-contained and makes no network requests. No installation is needed to try the demo.

1. In Coverage, observe how the two rules disagree at 71.0%. Change the local rule to greater than 71%. The agreement check passes even though both comparisons now reject the middle input.
2. In Artifacts, select EvaluationLog or AuditLog. Save JSON to inspect the selected result. Reset the rules and compare the same record again.
3. In References, break the link to T1 and restore it. This exercise changes a scratch copy independently of the coverage evaluation.
4. In Validation, inspect the saved CUE and fixture results. The browser recomputes decisions and performs the external reference lookup in JavaScript. It displays the recorded CUE results without invoking a CUE binary.

The original seven example files are included alongside the app. The app also records the operator names and labels both outcome arrays by their source when it generates an evaluation. This accommodates all four operator pairs. The initial seven files and the eight evaluation and audit variants have been validated against the pinned checkout.

![A missing threat reference passes the single-file check](docs/missing.png)

## Read the example

![How the seven documents connect](docs/chain.png)

Start with the objective G1, the capability C1 and its failure mode T1. The control CTL1 links G1 and T1. Its requirement AR1 asks only whether the two decisions agree. The policy selects the sdk-pr applicability group. The evaluation records a disagreement at equality. The audit records the gap and a recommendation. The reported coverage figures are synthetic.

## Repeat the checks

Use Python 3.9 or later, Ruby with its standard YAML library for the optional fixture count, and CUE v0.15.4 on PATH. From the folder containing this README run the following commands. The clone requires internet access. The two scripts use local files.

```sh
git clone https://github.com/gemaraproj/gemara.git spec
git -C spec checkout --detach 69714b08006c89d0ea49022e175f5994d1ca0949
python3 verify.py spec
ruby fixtures.rb spec
```

The files declare Gemara 1.6.0 as the target format. Validation here uses the pinned working tree, not a claim of validation against the published tag. Each JSON document is checked with its own CUE definition. The Python script checks a selection of links for this example only and recomputes all three pairs of decisions. It also demonstrates two mutations in temporary files. CUE rejects the undeclared local group. A separate lookup catches T9, a missing external threat. No SDK workflow is executed.

The Ruby script checks exit outcomes for 109 repository fixture rows across the same seven definitions. Expected totals are 24 accepted and 85 rejected. Run the repository’s own tests to check error messages and exclusions.

## Rebuild the demo

Edit [the HTML, CSS and JavaScript source](src/template.html) or the numbered JSON files. With the pinned checkout and tools above, run the following from the repository root.

```sh
python3 build.py spec
```

This regenerates `Gemara-PoC.html` with all seven documents and the output of both verification scripts embedded. The app is independent of the upstream projects. The two comparisons are isolated from the SDK source revisions linked below.

## Source snapshots

- [Gemara specification](https://github.com/gemaraproj/gemara/tree/69714b08006c89d0ea49022e175f5994d1ca0949)
- [Go SDK Makefile](https://github.com/gemaraproj/go-gemara/blob/3ef3eef13de6d2a2ebd5c4a24bb95cb88f1c668a/Makefile#L107-L121)
- [Go SDK CI](https://github.com/gemaraproj/go-gemara/blob/3ef3eef13de6d2a2ebd5c4a24bb95cb88f1c668a/.github/workflows/ci.yml)
