# Exploratory QML protocol

Question: how do a four-parameter two-qubit classifier and a four-parameter classical interaction logistic model behave on synthetic XOR under a shared objective-evaluation cap?

Train/test: independently generated 48/128 examples per seed; labels are sign of the product of two uniform features. No test-based tuning. Seeds 42, 123, 456. Both models use COBYLA, identical initial parameter vectors and at most 80 objective evaluations. Report test accuracy, log loss, optimization trace and termination status. The classical model explicitly includes the interaction feature, a strong task-informed baseline. Exact statevector expectations are not hardware measurements. Parameter and evaluation counts do not equate computational costs. No quantum advantage claim. This is an exploratory protocol, not a preregistration or publication.
