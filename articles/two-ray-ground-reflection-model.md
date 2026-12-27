---
title: Two-ray ground-reflection model
category: Radio frequency propagation model
summary: The two-rays ground-reflection model is a multipath radio propagation model which predicts the path losses between a transmitting antenna and a receiving antenna when they are in line of sight (LOS).
tags: radio frequency propagation model, ground, reflection, model
---

The two-rays ground-reflection model is a multipath radio propagation model which predicts the path losses between a transmitting antenna and a receiving antenna when they are in line of sight (LOS). Generally, the two antenna each have different height. The received signal having two distinct components, the LOS component and the reflection component formed predominantly by a single ground reflected wave.
- The 2-ray ground reflection model is a simplified propagation model used to estimate the path loss between a transmitter and a receiver in wireless communication systems, in order to estimate the actual communication paths used. It assumes that the signal propagates through two paths:
1) Direct Path: A direct line-of-sight path between the transmitter and receiver antennas.
2) Reflected path: The path through which the signal reflects off the ground before reaching the receiver.
## Mathematical derivation
Sources:
From the figure the received line of sight component may be written as
and the ground reflected component may be written as
where is the transmitted signal, is the length of the direct line-of-sight (LOS) ray, is the length of the ground-reflected ray, is the combined antenna gain along the LOS path, is the combined antenna gain along the ground-reflected path, is the wavelength of the transmission ( , where is the speed of light and is the transmission frequency), is ground reflection coefficient and is the delay spread of the model which equals . The ground reflection coefficient is
Note that the power decreases with as the inverse fourth power of the distance in the far field, which is explained by the destructive combination of the direct and reflected paths, which are roughly of the same in magnitude and are 180 degrees different in phase. is called "effective isotropic radiated power" (EIRP), which is the transmit power required to produce the same received power if the transmit antenna were isotropic.
## In logarithmic units
In logarithmic units :
Path loss :
## Power vs. distance characteristics
When the distance between antennas is less than the transmitting antenna height, two waves are added constructively to yield bigger power. As distance increases, these waves add up constructively and destructively, giving regions of up-fade and down-fade. As the distance increases beyond the critical distance or first Fresnel zone, the power drops proportionally to an inverse of fourth power of . An approximation to critical distance may be obtained by setting Δφ to π as the critical distance to a local maximum.
## An extension to large antenna heights
The above approximations are valid provided that , which may be not the case in many scenarios, e.g. when antenna heights are not much smaller compared to the distance, or when the ground cannot be modelled as an ideal plane . In this case, one cannot use and more refined analysis is required, see e.g.
## Propagation modeling for high-altitude platforms, UAVs, drones, etc.
The above large antenna height extension can be used for modeling a ground-to-the-air propagation channel as in the case of an airborne communication node, e.g. an UAV, drone, high-altitude platform. When the airborne node altitude is medium to high, the relationship does not hold anymore, the clearance angle is not small and, consequently, does not hold either. This has a profound impact on the propagation path loss and typical fading depth and the fading margin required for the reliable communication (low outage probability). and is also used for indoor communications, see e.g. and references therein.
The path loss [dB] of the 2-ray model is formally a special case with :
where , , and
which is valid the far field, = the critical distance.
## As a case of multi-slope model
The 2-ray ground reflected model may be thought as a case of multi-slope model with break point at critical distance with slope 20 dB/decade before critical distance and slope of 40 dB/decade after the critical distance. Using the free-space and two-ray model above, the propagation path loss can be expressed as
where and are the free-space and 2-ray path losses; is a minimum path loss (at smallest distance), usually in practice; dB or so. Note that and also follow from the law of energy conservation (since the Rx power cannot exceed the Tx power) so that both and break down when is small enough. This should be kept in mind when using these approximations at small distances (ignoring this limitation sometimes produces absurd results).

Sumber: Wikipedia Inggris (dump resmi Wikimedia). Lisensi: CC BY-SA 4.0. Asal: https://en.wikipedia.org/w/index.php?title=Two-ray_ground-reflection_model&oldid=1346124943
