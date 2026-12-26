---
title: Transformer (deep learning)
category: 2017 in artificial intelligence
summary: In deep learning, the transformer is a family of artificial neural network architectures based on the multi-head attention mechanism, in which input data such as text, images, or audio is converted to a sequence of numerical representations
tags: 2017 in artificial intelligence, google software, natural language processing, transformer, learning
---

In deep learning, the transformer is a family of artificial neural network architectures based on the multi-head attention mechanism, in which input data such as text, images, or audio is converted to a sequence of numerical representations called tokens, and each token is converted into a vector through an embedding layer. At each layer, each token is then contextualized within the scope of the context window with other (unmasked) tokens via a parallel multi-head attention mechanism, allowing the signal for key tokens to be amplified and less important tokens to be diminished. Because self-attention is permutation-equivariant, transformers typically add static or learned positional encodings to capture token order.
Because transformers do not process tokens one at a time, their computations can be parallelized across sequence positions during training more readily than those of recurrent neural networks like long short-term memory (LSTM). but have found many applications since. They are used in large-scale natural language processing, computer vision (vision transformers), reinforcement learning, audio, multimodal learning, robotics, and playing chess. It has also led to the development of pre-trained systems, such as generative pre-trained transformers (GPTs).
## History
## Predecessors
Before transformers, recurrent neural networks (RNNs) were widely used for sequence modelling and generation. A well-cited early example was the Elman network (1990). In theory, the information from one token can propagate arbitrarily far down the sequence, but in practice the vanishing-gradient problem leaves the model's state at the end of a long sentence without precise, extractable information about preceding tokens.
A key breakthrough was LSTM (originally described in a 1995 technical report and formally published in 1997), an RNN that introduced gating mechanisms to mitigate the vanishing gradient problem, allowing efficient learning of long-sequence modelling. One key architectural element was the use of multiplicative gating units , in which the outputs of some neurons modulate the outputs of others. These multiplicative units are conceptually distinct from the additive attention mechanism later introduced for sequence-to-sequence models.
Neural networks using multiplicative units were later called sigma-pi networks or higher-order networks . LSTM became the standard architecture for long sequence modelling until the 2017 publication of transformers. However, LSTM still used sequential processing, like most other RNNs. Specifically, RNNs operate one token at a time from first to last; they cannot operate in parallel over all tokens in a sequence.
Transformers allow parallel processing of tokens during training, but standard self-attention has computational and memory costs that grow quadratically with sequence length.
## Attention with seq2seq
The idea of encoder–decoder sequence transduction had been developed in the early 2010s; commonly cited as the originators that produced seq2seq are two concurrently published papers from 2014.
A 380M-parameter model for machine translation uses two long short-term memories (LSTM).
These early seq2seq models had no attention mechanism, and the state vector is accessible only after the last word of the source text was processed. Although in theory such a vector retains the information about the whole original sentence, in practice the information is poorly preserved. This is because the input is processed sequentially by one recurrent network into a fixed -size output vector, which is then processed by another recurrent network into an output. If the input is long, then the output vector would not be able to contain all relevant information, degrading the output. As evidence, reversing the input sentence improved seq2seq translation.
The RNN search model introduced an attention mechanism to seq2seq for machine translation to solve the bottleneck problem (of the fixed-size output vector), allowing the model to process long-distance dependencies more easily. The name is because it "emulates searching through a source sentence during decoding a translation".
In 2016, Google Translate was revamped to Google Neural Machine Translation, which replaced the previous model based on statistical machine translation. The GNMT system was a sequence-to-sequence model with eight LSTM layers in its encoder and eight in its decoder. The first encoder layer was bidirectional, the remaining seven encoder layers were unidirectional, and all eight decoder layers were unidirectional. It took nine months to develop, and it outperformed the statistical approach, which took ten years to develop.
## Parallelizing attention
Seq2seq models with attention (including self-attention) still suffered from the same issue with recurrent networks, which is that they are hard to parallelize, which prevented them from being accelerated on GPUs. In 2016, decomposable attention applied a self-attention mechanism to feedforward networks, which are easy to parallelize, and achieved state-of-the-art (SOTA) results in textual entailment with an order of magnitude fewer parameters than LSTMs. One of its authors, Jakob Uszkoreit, suspected that attention without recurrence would be sufficient for language translation, thus the title "attention is All you need". That hypothesis was against conventional wisdom at the time, and even his father Hans Uszkoreit, a well-known computational linguist, was skeptical.
The original encoder–decoder Transformer was introduced in the paper "Attention Is All You Need," submitted to arXiv on 2017-06-12. At the time, the focus of the research was on improving seq2seq for machine translation, by removing its recurrence to process all tokens in parallel, but preserving its dot-product attention mechanism to keep its text processing performance.
## AI boom era
Soon after developing the Transformer, researchers at Google used a decoder-only variation to generate fictitious Wikipedia articles. Transformer architecture is now used alongside many generative models that contribute to the ongoing AI boom.
The "reference implementation" of the original Transformer was written in a TensorFlow library. In language modelling, ELMo (2018) was a bi-directional LSTM that produces contextualized word embeddings, improving upon the line of research from bag of words and word2vec. It was followed by BERT (2018), an encoder-only transformer model. In October 2019, Google started using BERT to process search queries. In 2020, Google Translate replaced the previous RNN-encoder–RNN-decoder model by a transformer-encoder–RNN-decoder model.
Starting in 2018, the OpenAI GPT series of decoder-only transformers became state of the art in natural language generation. At the end of 2022, ChatGPT, a chatbot based on a fine-tuned variant of GPT-3.5, became unexpectedly popular, triggering a boom around large language models.
Transformers have been applied in modalities beyond text. Four days after the publication of "Attention is All You Need", a multimodal transformer architecture, MultiModel, was published by most authors of that paper. The vision transformer adapts the architecture to images by processing image patches as a sequence of tokens. Transformer models are also used in systems for image and video generation, although these systems differ in how they represent and process their inputs and outputs.
## Training
## Methods for stabilizing training
The original Transformer paper used a learning-rate warmup schedule: the learning rate increased linearly for the first 4,000 training steps and then decayed according to an inverse square-root schedule. This arrangement is called pre-LN; the original Transformer used post-LN.
## Regularization
The original transformer used dropout during training to reduce overfitting. Dropout was applied to the output of each sublayer before its residual connection and normalization, as well as to the sums of token embeddings and positional encodings. The original paper also used label smoothing, which replaces a certain target distribution with one that assigns a small amount of probability to alternative tokens. These techniques can improve generalization by going against overconfidence in the training targets.
## Distributed Training
Large transformer models are typically trained across multiple GPUs or other accelerators because their parameters, activations, and training data may not fit on a single device. Data parallelism copies the model across devices and splits different batches of training examples among them; gradients are then synchronized before parameters are updated. Model parallelism divides a model itself across devices. Tensor parallelism splits operations within individual layers, while pipeline parallelism assigns consecutive groups of layers to different devices.
## Pretrain-finetune
Many transformer-based language models are pretrained on large corpora using self-supervised objectives, and some are later fine-tuned for specific tasks. The dataset and objective vary by model. Common pretraining objectives include:
- next-token prediction in autoregressive language models documents a large number of natural language pretraining tasks. Some examples are:
- restoring or repairing incomplete or corrupted text. For example, the input, "Thank you me to your party week", might generate the output, "Thank you for inviting me to your party last week".
- translation between natural languages (machine translation)
- judging the pragmatic acceptability of natural language. For example, the following sentence might be judged "not acceptable", because even though it is syntactically well-formed, it is improbable in ordinary human usage: The course is jumping well.
While each of these tasks is trivial or obvious for human native speakers of the language (or languages), they have typically proved challenging for previous generations of machine learning architecture.
## Knowledge distillation
Knowledge distillation is a method for training a smaller model, called a "student", to reproduce the output behavior of a larger "teacher" model. In transformer models, the student can be trained using the teacher's output probability distribution, intermediate representations, or attention patterns in addition to the original training labels. Distillation can lower computational and memory requirements of deployment while keeping most of the teacher model's performance on a specified task.
## Tasks
In general, there are three classes of language modelling tasks: "masked", "autoregressive", and "prefixLM".
## Embedding
Each integer token identifier is converted into an embedding vector via a lookup table. Equivalently stated, it multiplies a one-hot representation of the token identifier by an embedding matrix . For example, if the input token's identifier is , then the one-hot representation is , and its embedding vector is The token embedding vectors are added to their respective positional encoding vectors (see below), producing the sequence of input vectors.
The dimension of an embedding vector is called hidden size or embedding size and written as . filter size (BERT), The computations for each attention head can be performed in parallel, which allows for fast processing. The outputs for the attention layer are concatenated to pass into the feedforward neural network layers.
Concretely, let the multiple attention heads be indexed by , then we have where contains the input representations to the attention layer (embeddings in the first layer and hidden states in later layers), and the matrices are projection matrices for attention head , and is a final projection matrix owned by the whole multihead attention module.
It is theoretically possible for each attention head to have a different head dimension , but that is rarely the case in practice.
As an example, in the smallest GPT-2 model, there are only self-attention mechanisms. It has the following dimensions: Since , its output projection matrix is a square matrix.
## Masked attention
Autoregressive decoders predict each token from earlier tokens . During training, causal self-attention can process all sequence positions in parallel while preventing position from attending to later positions . During inference, the model generates tokens autoregressively. This mask is applied before softmax by adding a matrix with at masked positions and elsewhere: The following matrix is commonly used in decoder self-attention modules, called "causal masking":
In words, it means that each token can pay attention to itself, and every token before it, but not any after it. A non-masked attention module can be thought of as a masked attention module where the mask has all entries zero. As an example of an uncommon use of mask matrix, the XLNet considers all masks of the form , where is a random permutation matrix.
## Encoder
An encoder consists of an embedding layer, followed by multiple encoder layers.
Each encoder layer consists of two major components: a self-attention mechanism and a feed-forward layer. It takes an input as a sequence of input vectors, applies the self-attention mechanism, to produce an intermediate sequence of vectors, then applies the feed-forward layer for each vector individually. Schematically, we have:
where stands for "feed-forward network". We can more succinctly write it as with the implicit convention that the is applied to each row of the matrix individually.
The encoder layers are stacked. The first encoder layer takes the sequence of input vectors from the embedding layer, producing a sequence of vectors. This sequence of vectors is processed by the second encoder, and so on. The output from the final encoder layer is then used by the decoder.
As the encoder processes the entire input all at once, every token can attend to every other token (all-to-all attention), so there is no need for causal masking.
## Decoder
A decoder consists of an embedding layer, followed by multiple decoder layers, followed by an un-embedding layer.
Each decoder consists of three major components: a causally masked self-attention mechanism, a cross-attention mechanism, and a feed-forward neural network. The decoder functions in a similar fashion to the encoder, but an additional attention mechanism is inserted which instead draws relevant information from the encodings generated by the encoders. This mechanism can also be called the encoder–decoder attention . was found to be easier to train, requiring no warm-up, leading to faster convergence.
input: Encoder input t_e
Decoder input t_d
output: Array of probability distributions, with shape (decoder vocabulary size x length(decoder output sequence))
/* encoder */
z_e ← encoder.tokenizer(t_e)
for each t in 1:length(z_e) do
z_e[t] ← encoder.embedding(z_e[t]) + encoder.positional_embedding(t)
for each l in 1:length(encoder.layers) do
layer ← encoder.layers[l]
/* first sublayer */
z_e_copy ← copy(z_e)
for each t in 1:length(z_e) do
z_e[t] ← layer.layer_norm(z_e[t])
z_e ← layer.multihead_attention(z_e, z_e, z_e)
for each t in 1:length(z_e) do
z_e[t] ← z_e[t] + z_e_copy[t]
/* second sublayer */
z_e_copy ← copy(z_e)
for each t in 1:length(z_e) do
z_e[t] ← layer.layer_norm(z_e[t])
z_e ← layer.feedforward(z_e)
for each t in 1:length(z_e) do
z_e[t] ← z_e[t] + z_e_copy[t]
for each t in 1:length(z_e) do
z_e[t] ← encoder.final_layer_norm(z_e[t])
/* decoder */
z_d ← decoder.tokenizer(t_d)
for each t in 1:length(z_d) do
z_d[t] ← decoder.embedding(z_d[t]) + decoder.positional_embedding(t)
for each l in 1:length(decoder.layers) do
layer ← decoder.layers[l]
/* first sublayer */
z_d_copy ← copy(z_d)
for each t in 1:length(z_d) do
z_d[t] ← layer.layer_norm(z_d[t])
z_d ← layer.masked_multihead_attention(z_d, z_d, z_d)
for each t in 1:length(z_d) do
z_d[t] ← z_d[t] + z_d_copy[t]
/* second sublayer */
z_d_copy ← copy(z_d)
for each t in 1:length(z_d) do
z_d[t] ← layer.layer_norm(z_d[t])
z_d ← layer.multihead_attention(z_d, z_e, z_e)
for each t in 1:length(z_d) do
z_d[t] ← z_d[t] + z_d_copy[t]
/* third sublayer */
z_d_copy ← copy(z_d)
for each t in 1:length(z_d) do
z_d[t] ← layer.layer_norm(z_d[t])
z_d ← layer.feedforward(z_d)
for each t in 1:length(z_d) do
z_d[t] ← z_d[t] + z_d_copy[t]
z_d ← decoder.final_layer_norm(z_d)
output_distributions ← []
for each t in 1:length(z_d) do
output_distributions.append(decoder.unembed(z_d[t]))
return output_distributions
## Terminology
The transformer architecture, being modular, allows variations. Several common variations are described here. where the block rows and columns correspond to prefix and continuation positions. Prefix tokens can attend to all prefix tokens; continuation tokens can attend to the prefix and earlier continuation tokens. This mask combines bidirectional attention within the prefix with causal attention over the continuation.
There are also mixed seq2seq models. For example, in 2020, Google Translate replaced the previous RNN-encoder–RNN-decoder model with a transformer-encoder–RNN-decoder model, as transformer-based decoders did not appear to significantly increase quality unlike the encoder, while the RNN decoder was much faster. both GPT-1 and BERT
Alternative activation functions are often used in combination with Gated Linear Units in the feedforward module. which is used in the Llama series. Other examples include ScaleNorm and FixNorm.
The original transformer paper reported using a learned positional encoding, but finding it not superior to the sinusoidal one.
## Efficient implementation
The transformer model has been implemented in standard deep learning frameworks such as TensorFlow and PyTorch. Transformers is a library produced by Hugging Face that supplies transformer-based architectures and pretrained models.
For repeated requests with the same prefix, an inference system may cache the prefix's key and value states and reuse them, provided the model and relevant settings match. This can reduce repeated computation; the cache consumes memory and may be invalidated when the prompt or model changes.
In general, when a user uses an autoregressive transformer to generate a continuation to a sequence of tokens, the model would first perform a forward-pass on this sequence, whereby the KV caches over this sequence are computed. This is called prefilling . After prefilling, the actual token generation is called decoding . Hyperscalers serving large Transformer models may use disaggregated inference , wherein prefilling and decoding are performed on separately specialized hardware.
## Continuous Batching
When using autoregressive transformer models, requests can have different input lengths and can finish generating at different times. Continuous batching adds new requests to batch and removes completed requests between decoding iterations instead of waiting for every request in a batch to finish. This can improve hardware utilization and throughput for concurrent workloads. Its effect on latency depends on the workload and scheduling policy.
## Quantization
Transformer models are often quantized for inference, meaning that weights, activations, or both are represented with lower-precision numerical formats than the floating point formats used during training. Quantization can reduce memory use and data transfer costs and can improve inference speed on hardware that supports low precision arithmetic. The trade off is that aggressive quantization can come at the cost of model accuracy or may need calibration and specialized quantization methods to perform well.
## FlashAttention
FlashAttention is an exact attention algorithm that tiles the computation to reduce data movement between high-bandwidth memory and on-chip SRAM. It avoids materializing the full attention matrix, reducing memory traffic and often improving speed and memory use on supported GPUs. The FlashAttention method is a communication-avoiding algorithm that fuses these operations into a single loop, increasing the arithmetic intensity. It is an online algorithm that computes the following quantities:
## Multi-Query Attention
Multi-Query Attention (MQA) changes the Multihead Attention mechanism. Whereas normally,
with Multi-Query Attention, there is just one , thus:
Sharing key and value projections across heads reduces the size of the KV cache and memory bandwidth required during autoregressive decoding; reported speed and quality effects depend on the model and task.
More generally, grouped-query attention (GQA) partitions attention heads into groups, each of which shares the key-value pair. MQA is GQA with one group, while standard Multihead Attention is GQA with the maximal number of groups.
Multihead Latent Attention (MLA) is an alternative attention design that compresses key–value representations into a low-dimensional latent vector. The compressed representation reduces the KV-cache memory required during inference; MLA is distinct from MQA, which shares key and value heads across query heads. The system accepts verified draft tokens and obtains a correction token when needed. With sampling, an acceptance and correction procedure can preserve the target model's output distribution. The speedup depends on draft-model cost, acceptance rate, and hardware.
Multi-token prediction (MTP) is a training objective that adds prediction heads for multiple future tokens. It can provide additional training signal, and some systems use MTP predictions to support speculative decoding; MTP is not, by itself, a general inference method that produces an arbitrary number of future tokens in one pass.
## Sub-quadratic transformers
Training transformer-based architectures can be expensive, especially for long inputs. Many methods have been developed to attempt to address the issue. In the image domain, Swin transformer is an efficient architecture that performs attention inside shifting windows. In the audio domain, SepTr decouples the attention in time and frequency domains. Long Range Arena (2020) is a standard benchmark for comparing the behavior of transformer architectures over long inputs.
The standard attention graph is either all-to-all or causal, both of which scales as where is the number of tokens in a sequence. In both cases, there are pairs of tokens such that one influences the other within the attention block. By pruning the attention graph, the number of pairs of token influences can drop below . Such architectures are often referred to as sparse attention, or sparse Transformers.
Sparse attention uses sparse attention patterns to reduce computation for long sequences. BigBird combines local-window, random, and global attention links; with fixed block sizes, this pattern can scale linearly with sequence length.
## Multimodality
Transformers can also be used/adapted for modalities (input or output) beyond just text, usually by finding a way to "tokenize" the modality.
Multimodal models can either be trained from scratch, or by finetuning. A 2022 study found that transformers pretrained only on natural language can be finetuned on only 0.03% of parameters and become competitive with LSTMs on a variety of logical and visual tasks, demonstrating transfer learning. LLaVA was a vision-language model composed of a language model (Vicuna-13B) and a vision model (ViT-L/14), connected by a learned projection layer. In its first training stage, the projection layer was trained while the vision encoder and language model were frozen; in the later visual-instruction-tuning stage, the vision encoder remained frozen while the projection layer and language model were fine-tuned.
Vision transformers adapt the transformer to computer vision by breaking down input images as a series of patches, turning them into vectors, and treating them like embedding vectors of tokens in a standard transformer.
Conformer combines self-attention with convolution modules to model both global and local patterns in speech. Whisper converts audio to log-Mel spectrogram features and processes them with convolutional layers and an encoder–decoder Transformer; it does not divide spectrograms into image-style patches.
Perceivers are a variant of transformers designed for multimodality.
For image generation, notable architectures are DALL-E 1 (2021), Parti (2022), Phenaki (2023), and Muse (2023). Unlike later models, DALL-E is not a diffusion model. Instead, it uses a decoder-only transformer that autoregressively generates a text, followed by the token representation of an image, which is then decoded by a discrete variational autoencoder (dVAE) into an image. Parti is an encoder–decoder transformer, where the encoder processes a text prompt, and the decoder generates a token representation of an image. Muse is an encoder-only transformer that is trained to predict masked image tokens from unmasked image tokens. During generation, all input tokens are masked, and the highest-confidence predictions are included for the next iteration, until all tokens are predicted.
- writing computer code based on requirements expressed in natural language.
- speech-to-text
Beyond traditional NLP, the transformer architecture has had success in other applications, such as:
- biological sequence analysis
- video understanding
- protein folding (such as AlphaFold)
- evaluating chess board positions. A transformer-based chess policy achieved an Elo rating of 2,895 in Lichess blitz games against human players without explicit search.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Transformer_%28deep_learning%29&oldid=1393420183
