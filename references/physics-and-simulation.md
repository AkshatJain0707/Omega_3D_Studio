# Physics and Simulation Reliability

## Units and dimensions
Choose a unit convention and verify it with known-size objects. Simulation quality depends on scale. Record mass, density, stiffness, damping, friction, restitution, gravity and solver settings with units.

## Rigid bodies
Check centre of mass, collision shape, contact margins, tunnelling, friction, restitution and solver iterations. Use convex decomposition or simplified collision proxies where appropriate; visually inspect contact against the rendered mesh.

## Cloth and soft bodies
Check mesh resolution, rest shape, mass distribution, bending/stretch stiffness, damping, self-collision, collision thickness, pinning and cache stability. Do not raise solver quality before confirming correct scale and collision geometry.

## Fluids and particles
Record domain bounds, voxel resolution, time step, viscosity, surface tension, particle radius, boundary conditions, seed and cache. Ensure the domain covers all motion. Validate splash, spray, foam and secondary particles as separate scales.

## Scientific validity
Artistic simulation is not evidence of real physical behaviour. If the scene is educational or scientific, cite the model, assumptions, boundary conditions and known limitations. Label exaggerations and avoid claiming predictive validity without validation.
