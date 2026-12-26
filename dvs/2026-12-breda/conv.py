import glob,io,os
from PIL import Image,ImageOps,ImageCms
s=ImageCms.createProfile('sRGB')
for f in glob.glob('/mnt/user-data/uploads/*.jpeg'):
    im=Image.open(f);icc=im.info['icc_profile'];im=ImageOps.exif_transpose(im)
    im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(icc)),s,outputMode='RGB')
    im.save(os.path.basename(f).split('-')[1].replace('jpeg','png'),compress_level=1)
