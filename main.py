from nifti2dicom import nifti2dicom_1file
from nifti2dicom import nifti2dicom_mfiles

in_file = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/images/volume-3.nii'
s_out_dir = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/s_output'

nifti_dir = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/images'
m_out_dir = 'D:/MACHINE LEARNING/Medical Imaging/Dataset/m_output'

nifti2dicom_1file(in_file, s_out_dir)
nifti2dicom_mfiles(nifti_dir, m_out_dir)