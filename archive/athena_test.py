import sys

sys.path.insert(0, 'C:/Users/ual-laptop/GitHub/athena/athena/vis/python')

import athena_read

print(f'\nathena_read imported successfully\n')

# ==========================================================
# Read athdf
# ==========================================================
import h5py

input_file = 'mrcol.out2.00003.athdf'
data = athena_read.athdf(input_file)

print('x-bounds: {0} to {1}'.format(data['x1f'][10], data['x1f'][11]))
print('y-bounds: {0} to {1}'.format(data['x2f'][20], data['x2f'][21]))
print('z-bounds: {0} to {1}'.format(data['x3f'][30], data['x3f'][31]))
# print('total energy: {0}'.format(data['Etot'][30,20,10]))
# print('x-momentum: {0}'.format(data['mom1'][30,20,10]))

print(f'\ntype: {type(data)}\n')
