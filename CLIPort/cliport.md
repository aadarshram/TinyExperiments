## Theory for cliport study and experiment

**Paper review:**
CLIPort: What and Where Pathways for Robotic Manipulation

2021

A two stream architecture with semantic and spatial pathways for vision based manipulation.
CLIPort is a language conditioned imiltation learning agent combining semantic understanding of CLIP and spatial precision of Transporter.

TODO: Read Transporter in detail. Ravens framework.

It is able to solve variety oftasks without any explicit representations of object poses, instance segmentations, memory, symbolic states or syntactic structures.

Can learn 1 multi-task policy for multiple tasks and is better than single task policies on each.

Efficiently ground abstract semantic concepts in precise spatial reasoning?

Models training on large scale data lack fine grained understanding on how to manipulate objects ie physical affordances.

Vaguely analogous to the two stream hypothesis in cognitive psychology.

Transporters widely used in rearrangement tasks. Key insight is formulating table top manipulation as a series of pick and place affordance predictions where the objective is to detect actions rather than detect objects and then learn a policy.

CLIP allows grounding semantic concepts without bounding boxes or instance segmentations.

So formulate it as language conditioned affordance prediction.

Key principle here: visual representations of actions that are equivarient to translation and rotations.- from Transporter.

Their method

Mainly table top pick and place manipulation.
Action is end effector pose (start, end) in SE(2)

State is observation o and language instruction l
O is top down orthographic RGB-D reconstruction.

Expert demos

Transporter for pick and place: First attend to local region to decide where to pick and then next compute place location by finding best match through cross correltion of deep visual features.

So the policy is composed of 2 action value modules Q functions-
pick module decides where to pick and conditoned on this pick action place module decides where to place.
Uses CNNs - which are translationally equivariant by design.

The pick module outputs a dense pixlwise prediciton of Q values for pick and pick action which is pick coordinate is argmax.

Now the place module-
Observation is smaller crop of the total observation centered at pick location and outputs a query feature embedding 

Third network consumes full input and outputs a key feature embedding,

Then the place action values are cross correlation of query and key features. (2D convolution).

In order to consider rotations, they manually try k discrete rotations and pass each as query(in the pick crop).

Similar way any motion primitive can be handled as long as you parameterize it by two end effector poses at each timestep.

To incorporate langage input they make a two stream architecture,- semantic and spatial pathways.

Semantic stream is conditioned with language at the bottleneck and fused with intermediate features from the spatial stream.

Model architecture:

Semantic: 
RGB image encode via frozen CLIP and decode (skip connections) to predict affordance map.

Spatial:
Encode RGB_D imahes via transporternet and the decoded features are laterally fused with the semantic stream.

Language is encoded by CLIP and tiled langauge features are condioning the decoder of semantic stream.
(bring to same no.of channels and do element wise product)


Each lateral connection is concat across channels and 1x1 conv to reduce channel dimension.

CLIP is essential for few shot learning.


Lot more can be learnt. visit back.


Transporter nets first pays tatenton to find pick location as heatmap. And then transports this feature across the space to find place location. Then executes the task.

This allows generalizatiion.



## Experiment

1. Simplfiied setup in colab for play:

lets not do SE(2) rotations yet. Only tabletop pick and place translations in pose.

FCNs are translationally equivarient so thats good.

In this simplifie darchtecture, you start with no 2 stream business at all.

Simple Resnet hourglass model as in transporternets and CLIP sentence encoder and conditioning only ONCE in the bottleneck.

Hypothesis: 
1. Since CLIP image encoder is not used useen semantic tasks will fail.
2. This setup possibly is against CLIps main idea - of what and where pathways.

But the question is- is it enough? or how do you build from minimal?

This I think has been ablated in the paper claiming the high level language features corrupt the low level spatial features.


Their main say is then , as I understand it-
Have two streams and let them be thier specialist - one for semantic and another for spatial.


But to start with I want to better undertsna dwhy the minimal language conditoned transporter is poor. Seems like a first intuitive choice to make a language conditoned policy.
