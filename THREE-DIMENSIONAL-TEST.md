# Three-dimensional test
Actually executed NumPy test, seed 42, 1000 random unit direction pairs, 200 iterations per mode. Rodrigues rotation by theta=2pi/phi², radial gain g=pi/e. Direction normalized for numerical stability, radial gain tracked separately.
Axes: fixed z; local cross(a,b); feedback cross(a,b)+a-b. Normalize axis before rotation. Update b,a=a,rotated(a).
Ensemble covariance eigenvalues:
fixed .32818934 .32828141 .34352925
local .31579997 .33609543 .34810460
feedback .32882322 .33414145 .33703533
Representative individual trajectory (initial first random direction and previous y axis, 201 samples including initial):
fixed .32388597 .33571239 .34040164
local 4.54405222e-17 .131311732 .868688268
feedback .24687219 .37618094 .37694639 (first value actual stdout .24687267; use stdout value).
Maximum single-step gain errors below 9e-16.
Feedback axis is an assumed rule, not derived; equal weighting is a structural choice. Two random directions are supplied. Full directional span does not establish isotropy or chaos. Radial growth remains unbounded g^n. Fixed axis can span 3D linearly but stays on a cone. No higher dimensions or lattice used.
Reproduction: rng=np.random.default_rng(42); for each mode draw a,b independently with rng.normal(size=(1000,3)), normalize rows, save initial a. Each step rotate by Rodrigues formula, accumulate a.T@a/1000/200. Individual trajectory starts initial[0], b=[0,1,0], same update, covariance hist.T@hist/201. No claim of physical validation.