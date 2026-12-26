---
title: Tractography
category: Magnetic resonance imaging
summary: In neuroscience, tractography is a 3D modeling technique used to visually represent nerve tracts using data collected by diffusion MRI.
tags: magnetic resonance imaging, tractography
---

In neuroscience, tractography is a 3D modeling technique used to visually represent nerve tracts using data collected by diffusion MRI.
In addition to the long tracts that connect the brain to the rest of the body, there are complicated neural circuits formed by short connections among different cortical and subcortical regions. The existence of these tracts and circuits has been revealed by histochemistry and biological techniques on post-mortem specimens. Nerve tracts are not identifiable by direct exam, CT, or MRI scans. This difficulty explains the paucity of their description in neuroanatomy atlases and the poor understanding of their functions.
The most advanced tractography algorithm can produce 90% of the ground truth bundles, but it still contains a substantial amount of invalid results.
## MRI technique
Tractography is performed using data from diffusion MRI. The free water diffusion is termed "isotropic" diffusion. If the water diffuses in a medium with barriers, the diffusion will be uneven, which is termed anisotropic diffusion. In such a case, the relative mobility of the molecules from the origin has a shape different from a sphere. This shape is often modeled as an ellipsoid, and the technique is then called diffusion tensor imaging. Barriers can be many things: cell membranes, axons, myelin, etc.; but in white matter the principal barrier is the myelin sheath of axons. Bundles of axons provide a barrier to perpendicular diffusion and a path for parallel diffusion along the orientation of the fibers.
Anisotropic diffusion is expected to be increased in areas of high mature axonal order. Conditions where the myelin or the structure of the axon are disrupted, such as trauma, tumors, and inflammation reduce anisotropy, as the barriers are affected by destruction or disorganization.
Anisotropy is measured in several ways. One way is by a ratio called fractional anisotropy (FA). An FA of 0 corresponds to a perfect sphere, whereas 1 is an ideal linear diffusion. Few regions have FA larger than 0.90. The number gives information about how aspherical the diffusion is but says nothing of the direction.
Each anisotropy is linked to an orientation of the predominant axis (predominant direction of the diffusion). Post-processing programs are able to extract this directional information.
This additional information is difficult to represent on 2D grey-scaled images. To overcome this problem, a color code is introduced. Basic colors can tell the observer how the fibers are oriented in a 3D coordinate system, this is termed an "anisotropic map". The software could encode the colors in this way:
- Red indicates directions in the X axis: right to left or left to right.
- Green indicates directions in the Y axis: posterior to anterior or from anterior to posterior.
- Blue indicates directions in the Z axis: inferior to superior or vice versa.
The technique is unable to discriminate the "positive" or "negative" direction in the same axis.
## Mathematics
Using diffusion tensor MRI, one can measure the apparent diffusion coefficient at each voxel in the image, and after multilinear regression across multiple images, the whole diffusion tensor can be reconstructed.
Suppose there is a fiber tract of interest in the sample. Following the Frenet–Serret formulas, we can formulate the space-path of the fiber tract as a parameterized curve:
where is the tangent vector of the curve. The reconstructed diffusion tensor can be treated as a matrix, and we can compute its eigenvalues and eigenvectors . By equating the eigenvector corresponding to the largest eigenvalue with the direction of the curve:
we can solve for given the data for . This can be done using numerical integration, e.g., using Runge–Kutta, and by interpolating the principal eigenvectors.

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Tractography&oldid=1378910549
