# How Much Accuracy Can a Video Classifier Get From the Room Alone?

A teacher spends most of a lecture writing on the board. Imagine a classifier that answers “writing” every time it recognizes that recording. It would get plenty of clips right, including clips it had never seen. How would you tell whether your action-recognition model had learned anything more useful?

My master's research on teaching methods used ten classroom lecture videos. A fifty-minute lecture can yield hundreds of clips, but when I think about evaluating a model on a different classroom, I still count that lecture as one recording. That distinction motivated a small experiment anyone can run on a laptop.

## Give a classifier the answer to the wrong question

Suppose we want to distinguish writing from speaking. Make twelve synthetic recordings with twenty labeled clips each. In six recordings the teacher writes in sixteen clips and speaks in four. Reverse those counts in the other six. Across the dataset, both actions are equally common.

Now give a classifier one input: the recording ID. During training it counts the labels for each recording. At test time it predicts the most frequent training label for that ID. For an unfamiliar ID it falls back to the most frequent label across training, breaking ties alphabetically. It sees zero pixels. Giving it the ID directly is deliberate: we can measure the value of perfect recording recognition without guessing whether a neural network can infer identity from the blackboard, camera angle or lighting.

## Change which clips the classifier gets to see

For the first split, hold out every fourth clip from every recording. Five clips per recording go into the test set. Four of those five carry the recording's dominant label. The classifier gets **48 of 60 right, or 80%**. Every test clip is distinct. Every test recording is familiar.

For the second split, train on eight complete recordings and hold out the other four. Both sets contain equal numbers of writing-heavy and speaking-heavy lectures. All four test IDs are unfamiliar, so the classifier makes the same prediction for all eighty clips. It gets **40 of 80 right, or 50%**.

The 30-point difference is a property of this constructed dataset and its lookup rule. It gives no estimate of leakage in my thesis or of the accuracy a real video model would lose. What it establishes is narrower and reproducible: balanced classes and distinct test clips can coexist with a strong recording-identity shortcut. [Run the complete Python experiment](../../examples/video-split-leakage/README.md).

## Choose the split that matches the next prediction

A tool that helps annotate the rest of a partially labeled lecture may legitimately use that lecture's earlier clips. For that job I would train on the labeled prefix and test on later footage. Our every-fourth-clip split allows training clips from the future, so even its 80% answers a different question.

For a tool that will analyze a newly uploaded lecture, keep every clip derived from one recording in one partition. Assign the original recording first, then cut windows or generate augmentations. Otherwise two overlapping six-second windows can share five seconds of footage and still have different filenames.

If the promise extends to a new teacher, group by teacher. If it extends to a new school, hold out a school. A recording-level split can put the same teacher, clothes and room on both sides. The split unit follows the deployment claim. Scikit-learn's grouped cross-validation guide shows how to keep groups together and discusses the tradeoff when folds also need similar class proportions. [Grouped cross-validation guide](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data).

## Audit the claim before training the expensive model

Keep a manifest with each clip's original recording ID, start and end time, teacher ID when available, label and assigned partition. For an unseen-recording evaluation, this small check belongs immediately after split creation:

```python
training_ids = {clip.recording for clip in train}
test_ids = {clip.recording for clip in test}
assert training_ids.isdisjoint(test_ids)
```

That assertion trusts the manifest. A re-encoded copy of Monday's lecture with a new ID will pass. Before assigning partitions, trace exports back to their original capture and give copies the same group ID. Then count clips per action in each held-out recording. If a rare action appears in only one lecture, the dataset cannot test that action on an unseen lecture while also providing a training example of it. Report that gap explicitly.

I would also show the score for each held-out lecture beside the pooled clip score. A long, easy lecture can dominate the pooled result. Equal weighting by lecture answers what performance looks like for a typical lecture in the test set. With only a handful of lectures, show the individual results so readers can see how much one difficult room changes the picture.

The most informative line in this experiment's output is the one beside 80%: **12 shared recordings**. Put that count beside your next validation score. A reader can then tell whether the model faced a familiar room or walked into a new one.
