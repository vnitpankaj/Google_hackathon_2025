# 🏠 Rental Law AI Assistant

An advanced AI-powered platform for analyzing rental contracts and providing legal guidance using RAG (Retrieval-Augmented Generation) technology. This system covers rental laws from California, Washington, and Texas.

## 🌟 Features

- **🤖 Advanced RAG Pipeline**: Combines vector search with AI analysis
- **📚 Comprehensive Law Database**: Covers rental laws from 3 states
- **🔍 AI-Powered Analysis**: Uses Gemini 1.5 Flash for intelligent insights
- **📄 Contract Analysis**: Multiple analysis types (comprehensive, summary, compliance, clauses)
- **❓ Legal Q&A**: Get instant answers to rental law questions
- **🔒 Privacy-First**: Your data stays private and secure
- **📊 Visual Analytics**: Interactive charts and statistics
- **🎯 State-Specific**: Tailored analysis for California, Washington, and Texas

## 🛠️ Technology Stack

- **🤖 AI Model**: Google Gemini 1.5 Flash
- **🔍 Vector Database**: FAISS with all-MiniLM-L6-v2 embeddings
- **🌐 Web Framework**: Streamlit
- **📊 Data Visualization**: Plotly
- **🐍 Programming Language**: Python
- **📚 Data Sources**: Rental law databases and legal resources

## 📋 Prerequisites

- Python 3.8 or higher
- Google Gemini API key
- Internet connection for initial data collection

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ghackthon
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API key**
   - Get your Google Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a `.env` file in the project root:
   ```bash
   cp env_example.txt .env
   ```
   - Edit `.env` and add your API key:
   ```
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

4. **Collect rental law data**
   ```bash
   python data_collector.py
   ```

5. **Build the vector database**
   ```bash
   python vector_database.py
   ```

## 🎯 Usage

### Starting the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

### Using the Application

1. **Dashboard**: Overview and quick actions
2. **Contract Analysis**: Upload or paste rental contracts for analysis
3. **Legal Q&A**: Ask specific legal questions
4. **Database**: Explore the law database and search functionality
5. **About**: Information about the system and legal disclaimers

### Analysis Types

- **Comprehensive**: Full contract analysis with legal compliance
- **Summary**: Key terms and conditions summary
- **Compliance**: State-specific compliance checking
- **Clauses**: Detailed clause-by-clause analysis

## 📁 Project Structure

```
ghackthon/
├── app.py                 # Main Streamlit application
├── data_collector.py      # Web scraping for rental law data
├── vector_database.py     # FAISS vector database implementation
├── gemini_analyzer.py     # Gemini AI analysis engine
├── rag_pipeline.py        # Main RAG pipeline orchestrator
├── requirements.txt       # Python dependencies
├── env_example.txt        # Environment variables template
├── README.md             # This file
└── rental_laws_data.json # Collected rental law data (generated)
```

## 🔧 Configuration

### Environment Variables

- `GOOGLE_API_KEY`: Your Google Gemini API key (required)

### Customization

You can modify the following aspects:

- **Embedding Model**: Change the model in `vector_database.py`
- **Analysis Prompts**: Customize prompts in `gemini_analyzer.py`
- **UI Styling**: Modify CSS in `app.py`
- **Data Sources**: Add more states or sources in `data_collector.py`

## 📊 Data Sources

The system currently covers rental laws from:
- **California**: Comprehensive tenant rights and landlord obligations
- **Washington**: State-specific rental regulations
- **Texas**: Texas property code and rental laws

## 🔒 Privacy & Security

- All data processing happens locally
- No contract data is stored permanently
- API calls are made securely to Google's servers
- User privacy is protected throughout the process

## ⚠️ Legal Disclaimer

**Important**: This AI assistant provides general information and analysis for educational purposes only. It is not a substitute for professional legal advice. Always consult with a qualified attorney for specific legal matters.

The information provided may not be complete, accurate, or up-to-date. Laws change frequently, and this tool may not reflect the most current legal developments.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

If you encounter any issues:

1. Check the troubleshooting section below
2. Review the error logs
3. Ensure your API key is correctly configured
4. Verify all dependencies are installed

## 🔧 Troubleshooting

### Common Issues

1. **API Key Error**
   - Ensure your Google API key is valid and has access to Gemini
   - Check that the `.env` file is in the correct location

2. **Data Collection Issues**
   - Verify internet connection
   - Check if the source website is accessible
   - Review the scraping logic in `data_collector.py`

3. **Vector Database Issues**
   - Ensure sufficient disk space for the index
   - Check that the embedding model can be downloaded

4. **Streamlit Issues**
   - Verify all dependencies are installed
   - Check Python version compatibility

### Performance Optimization

- Use a GPU for faster embedding generation (if available)
- Adjust the number of search results based on your needs
- Consider using a smaller embedding model for faster processing

## 🚀 Future Enhancements

- [ ] Support for more states
- [ ] PDF document processing
- [ ] Multi-language support
- [ ] Advanced contract comparison
- [ ] Legal document generation
- [ ] Integration with legal databases
- [ ] Mobile app version
- [ ] API endpoints for external integration

## 📞 Contact

For questions or support, please open an issue in the repository.

---

**Built with ❤️ for the legal tech community** 