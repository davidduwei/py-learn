/**
 * 1.使用nodesjs 将指定目录下所有的sourcemap相关文件按照一样的层级剪切到另一个指定的目录下，如果该指定目录不存在就新建
 * 2.剪切后 指定目录压缩上传到配置的接口位置
 *  @param sourceDir 源目录
 * @param targetDir 目标目录
 */

import * as fs from 'fs';
import * as path from 'path';
const archiver = require('archiver');
const axios = require('axios');

// 配置上传接口
const UPLOAD_API_URL = 'https://example.com/api/upload'; // 替换为实际的上传接口
const UPLOAD_HEADERS = {
  'Content-Type': 'multipart/form-data'
}; // 根据实际接口要求修改

async function moveSourceMapFiles(sourceDir: string, targetDir: string): Promise<void> {
  // 检查源目录是否存在
  if (!fs.existsSync(sourceDir)) {
    console.error(`Source directory ${sourceDir} does not exist.`);
    return;
  }

  // 创建目标目录（如果不存在）
  if (!fs.existsSync(targetDir)) {
    fs.mkdirSync(targetDir, { recursive: true });
    console.log(`Created target directory: ${targetDir}`);
  }

  // 递归遍历源目录
  function traverseDirectory(currentDir: string): void {
    const files = fs.readdirSync(currentDir);

    for (const file of files) {
      const fullPath = path.join(currentDir, file);
      const stats = fs.statSync(fullPath);

      if (stats.isDirectory()) {
        // 递归处理子目录
        traverseDirectory(fullPath);
      } else if (stats.isFile() && file.endsWith('.map')) {
        // 处理sourcemap文件
        // 计算相对路径
        const relativePath = path.relative(sourceDir, fullPath);
        // 计算目标文件路径
        const targetPath = path.join(targetDir, relativePath);
        
        // 创建目标文件所在的目录（如果不存在）
        const targetFileDir = path.dirname(targetPath);
        if (!fs.existsSync(targetFileDir)) {
          fs.mkdirSync(targetFileDir, { recursive: true });
        }

        // 剪切文件（先复制再删除）
        console.log(`Moving ${fullPath} to ${targetPath}`);
        fs.copyFileSync(fullPath, targetPath);
        fs.unlinkSync(fullPath);
      }
    }
  }

  // 开始遍历
  traverseDirectory(sourceDir);
  console.log('Sourcemap files moved successfully!');
  
  // 压缩目标目录
  const zipPath = path.join(path.dirname(targetDir), `${path.basename(targetDir)}.zip`);
  compressDirectory(targetDir, zipPath);
  
  // 上传压缩文件
  uploadFile(zipPath);
}

/**
 * 压缩目录为zip文件
 * @param directory 要压缩的目录
 * @param outputPath 输出zip文件路径
 */
function compressDirectory(directory: string, outputPath: string): void {
  console.log(`Compressing directory ${directory} to ${outputPath}...`);
  
  // 创建输出流
  const output = fs.createWriteStream(outputPath);
  const archive = archiver('zip', {
    zlib: { level: 9 } // 最高压缩级别
  });
  
  // 监听事件
  output.on('close', () => {
    console.log(`Compression completed! Total size: ${archive.pointer()} bytes`);
  });
  
  archive.on('error', (err: Error) => {
    throw err;
  });
  
  // 管道连接
  archive.pipe(output);
  
  // 添加目录内容
  archive.directory(directory, false);
  
  // 完成压缩
  archive.finalize();
}

/**
 * 上传文件到接口
 * @param filePath 要上传的文件路径
 */
async function uploadFile(filePath: string): Promise<void> {
  console.log(`Uploading file ${filePath} to ${UPLOAD_API_URL}...`);
  
  try {
    // 读取文件
    const fileData = fs.readFileSync(filePath);
    
    // 创建FormData
    const FormData = require('form-data');
    const formData = new FormData();
    formData.append('file', fileData, path.basename(filePath));
    
    // 上传文件
    const response = await axios.post(UPLOAD_API_URL, formData, {
      headers: {
        ...UPLOAD_HEADERS,
        ...formData.getHeaders()
      }
    });
    
    console.log('Upload successful!');
    console.log('Response:', response.data);
    
    // 上传完成后删除压缩文件
    fs.unlinkSync(filePath);
    console.log(`Deleted temporary zip file: ${filePath}`);
    
  } catch (error) {
    console.error('Upload failed:', error);
  }
}

// 示例用法
// moveSourceMapFiles('./dist', './sourcemaps');

module.exports = moveSourceMapFiles;
