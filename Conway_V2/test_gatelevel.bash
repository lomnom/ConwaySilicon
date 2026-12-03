bash flatten.bash && make MODE=flattened

# Clean up
rm sim_build/cmds.f
rm sim_build/sim.vvp
rmdir sim_build
rm results.xml